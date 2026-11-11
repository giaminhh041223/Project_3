"""Validate protocol labels on BOL cycle 5 for all 47 Severson cells.

Reads one BOL trace per cell (47 traces), reconstructs SoC from stored Qc with
the same caveat as soc_stage.py (0% assumed at charge start; NOT measured SoC),
and checks the percentage in the policy label against the rate-switch point or
the end of the fast phase when both rates are equal.

Outputs:
  out/bol_traces/trace_cell{idx}_cyc5.csv
  out/bol_label_check.csv
  out/bol_label_stats.json
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np

from soc_stage import (
    FAST_CURRENT,
    NOMINAL_AH,
    REST_CURRENT,
    V_LIMIT,
    find_rate_switch,
    first_sustained,
    label_percent,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MAT = ROOT / "v2" / "data" / "severson" / "raw" / "2018-02-20_batchdata_updated_struct_errorcorrect.mat"
OUT = HERE / "out"
TRACES = OUT / "bol_traces"
EXPECTED_SHA = "3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845"
FIELDS = ["I", "V", "T", "t", "Qc", "Qd"]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    digest = sha256(MAT)
    if digest != EXPECTED_SHA:
        print(f"sha256 mismatch: {digest}")
        return 1
    TRACES.mkdir(parents=True, exist_ok=True)

    stage = {}
    with (OUT / "stage_table.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            stage[int(row["cell_index"])] = row

    rows = []
    with h5py.File(MAT, "r") as handle:
        batch = handle["batch"]
        for cell in range(47):
            cycles_group = handle[batch["cycles"][cell, 0]]
            summary = handle[batch["summary"][cell, 0]]
            summary_cycle = np.asarray(summary["cycle"]).ravel()
            summary_qc = np.asarray(summary["QCharge"]).ravel()
            summary_qd = np.asarray(summary["QDischarge"]).ravel()
            positions = np.flatnonzero(summary_cycle == 5)
            if not positions.size:
                rows.append({"cell": cell, "status": "missing_cycle5", "label_percent": label_percent(stage[cell]["policy"])})
                continue
            position = int(positions[0])
            data = {}
            for field in FIELDS:
                data[field] = np.asarray(handle[cycles_group[field][position, 0]]).ravel().astype(float)
            n = min(len(data[f]) for f in FIELDS)
            t, current, voltage, temp = data["t"][:n], data["I"][:n], data["V"][:n], data["T"][:n]
            qc = np.maximum.accumulate(data["Qc"][:n])
            qd = np.maximum.accumulate(data["Qd"][:n])
            qc_end = float(qc[-1]) or float(summary_qc[position])
            qd_end = float(qd[-1]) or float(summary_qd[position])

            path = TRACES / f"trace_cell{cell}_cyc5.csv"
            with path.open("w", encoding="utf-8", newline="") as csv_handle:
                writer = csv.writer(csv_handle, quoting=csv.QUOTE_MINIMAL)
                writer.writerow(["t_min", "current_a", "voltage_v", "temp_c", "q_charge_ah", "q_discharge_ah", "soc_charge_pct", "soc_discharge_pct"])
                for k in range(n):
                    writer.writerow([
                        f"{t[k]:.6f}", f"{current[k]:.5f}", f"{voltage[k]:.5f}", f"{temp[k]:.5f}",
                        f"{qc[k]:.7f}", f"{qd[k]:.7f}",
                        f"{(100.0 * qc[k] / qc_end):.4f}",
                        f"{(100.0 * (1.0 - qd[k] / qd_end)):.4f}" if qd_end else "",
                    ])

            start = first_sustained(current > FAST_CURRENT, 3)
            if start is None:
                rows.append({"cell": cell, "status": "no_fast_charge", "label_percent": label_percent(stage[cell]["policy"])})
                continue
            plateau = float(np.median(current[start : start + 40]))
            rest = first_sustained(current < REST_CURRENT, 10, start)
            v_limit = first_sustained(voltage >= V_LIMIT, 5, start)
            scan_end = (v_limit + 6) if v_limit is not None else (rest if rest is not None else len(current))
            switch, second = find_rate_switch(t, current, start, scan_end, rest)
            discharge = first_sustained(current < -1.0, 3, start)
            charge_end = None
            if discharge is not None:
                charged = np.flatnonzero(current[:discharge] > 0.02)
                charge_end = int(charged[-1]) if charged.size else None

            def soc(index, basis):
                return None if index is None else round(100.0 * qc[index] / basis, 2)

            # The protocol label marks the first sustained departure from the
            # initial current plateau (rate step up/down or end of fast phase),
            # not necessarily a sustained rest. Detect that boundary directly.
            transition = None
            for k in range(start + 40, len(current) - 2):
                if abs(float(current[k]) - plateau) > 0.5:
                    if abs(float(current[k + 1]) - plateau) > 0.5 or abs(float(current[k + 2]) - plateau) > 0.5:
                        transition = k
                        break
            label = label_percent(stage[cell]["policy"])
            has_switch = second is not None
            measured = soc(transition, qc_end) if transition is not None else (soc(switch, qc_end) if has_switch else soc(rest, qc_end))
            row = {
                "cell": cell,
                "channel": stage[cell]["channel"],
                "policy": stage[cell]["policy"],
                "label_percent": label,
                "mechanism": "rate_switch" if has_switch else "first_transition",
                "measured_soc_pct": measured,
                "delta_points": None if (measured is None or label is None) else round(measured - label, 2),
                "first_plateau_a": round(plateau, 3),
                "second_plateau_a": None if second is None else round(second, 3),
                "qc_at_switch_ah": None if switch is None else round(float(qc[switch]), 4),
                "soc_first_transition_qc": soc(transition, qc_end),
                "first_transition_a": None if transition is None else round(float(current[transition]), 3),
                "soc_rate_switch_qc": soc(switch, qc_end),
                "soc_charge_rest_qc": soc(rest, qc_end),
                "soc_voltage_limit_qc": soc(v_limit, qc_end),
                "soc_charge_end_qc": soc(charge_end, qc_end),
                "time_to_3p6_min": None if v_limit is None else round(float(t[v_limit] - t[start]), 3),
                "cv_duration_min": None if (v_limit is None or charge_end is None) else round(float(t[charge_end] - t[v_limit]), 3),
                "qc_end_ah": round(qc_end, 4),
                "qd_end_ah": round(qd_end, 4),
                "summary_qc_ah": round(float(summary_qc[position]), 4),
                "summary_qd_ah": round(float(summary_qd[position]), 4),
                "qc_check": abs(qc_end - float(summary_qc[position])) < 1e-3,
                "qd_check": abs(qd_end - float(summary_qd[position])) < 1e-3,
                "status": "checked" if (label is not None and measured is not None) else "unlabeled_or_unmeasured",
            }
            rows.append(row)

    fields = list(rows[0].keys())
    with (OUT / "bol_label_check.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)

    checked = [r for r in rows if r.get("status") == "checked"]
    deltas = [abs(r["delta_points"]) for r in checked if r["delta_points"] is not None]
    within = lambda x: sum(1 for d in deltas if d <= x)
    stats = {
        "cells": 47,
        "labeled": sum(1 for r in rows if r.get("label_percent") is not None),
        "checked": len(checked),
        "unlabeled": [r["cell"] for r in rows if r.get("label_percent") is None],
        "within_0p65_points": within(0.65),
        "within_1_point": within(1.0),
        "within_2_points": within(2.0),
        "median_abs_delta_points": float(np.median(deltas)) if deltas else None,
        "max_abs_delta_points": max(deltas) if deltas else None,
        "qc_qd_failures": [r["cell"] for r in rows if r.get("qc_check") is False or r.get("qd_check") is False],
        "source": {"path": str(MAT.relative_to(ROOT)), "sha256": digest, "bytes": MAT.stat().st_size},
        "soc_definition": "reconstructed Qc/Qc_end; 0% assumed at charge start; NOT measured SoC",
        "caveat": "4 VarCharge-* cells have no % in policy label and are traced but not label-checked",
    }
    (OUT / "bol_label_stats.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(stats, indent=2))
    return 1 if stats["qc_qd_failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
