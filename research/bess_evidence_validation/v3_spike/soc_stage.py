"""Reconstruct SoC from stored cumulative charge and describe fast-charge phases per stage.

SoC is reconstructed from the dataset's cumulative charge (Qc, Ah) with the assumption that
each charge starts at 0 % and each discharge at 100 % of that cycle's own capacity. It is NOT
measured SoC and there is no BMS ground truth in this dataset.

Outputs: out/soc_stage_table.csv, out/soc_stats.json
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
NOMINAL_AH = 1.1
V_LIMIT = 3.5995
FAST_CURRENT = 3.5
REST_CURRENT = 0.5


def first_sustained(mask: np.ndarray, run: int, start: int = 0) -> int | None:
    hits = np.flatnonzero(mask[start:])
    if not hits.size:
        return None
    for position in hits:
        begin = start + int(position)
        if mask[begin : begin + run].all():
            return begin
    return None


def load_trace(path: Path) -> dict[str, np.ndarray]:
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    return {
        "t": np.array([float(r["t_min"]) for r in rows]),
        "i": np.array([float(r["current_a"]) for r in rows]),
        "v": np.array([float(r["voltage_v"]) for r in rows]),
        "temp": np.array([float(r["temp_c"]) for r in rows]),
        "qc": np.array([float(r["q_charge_ah"]) for r in rows]),
        "qd": np.array([float(r["q_discharge_ah"]) for r in rows]),
    }


def label_percent(policy: str) -> int | None:
    begin = policy.find("(")
    end = policy.find("%", begin)
    if begin < 0 or end < 0:
        return None
    try:
        return int(policy[begin + 1 : end])
    except ValueError:
        return None


def find_rate_switch(
    t: np.ndarray, current: np.ndarray, start: int, limit: int, rest_idx: int | None
) -> tuple[int | None, float | None]:
    """Detect a sustained rate step in either direction; a CV taper decays and is rejected."""
    plateau = float(np.median(current[start : start + 40]))
    stop = min(limit, len(current) - 5)
    for k in range(start + 40, max(start + 41, stop)):
        if not (abs(current[k] - plateau) > 0.5 and current[k] > REST_CURRENT + 0.2):
            continue
        t0 = float(t[k])
        upper = t0 + 1.3
        if rest_idx is not None:
            upper = min(upper, float(t[rest_idx]) - 1e-6)
        window_mask = (t >= t0 + 0.3) & (t <= upper)
        if window_mask.sum() < 10:
            continue
        window = current[window_mask]
        level = float(np.median(window))
        hold = float(np.mean(np.abs(window - level) <= 0.1))
        later = np.flatnonzero(t >= t0 + 1.5)
        persists = True
        if later.size and (rest_idx is None or int(later[0]) < rest_idx):
            persists = abs(float(current[int(later[0])]) - level) <= 0.2
        if abs(level - plateau) >= 0.5 and level >= 0.8 and hold >= 0.8 and persists:
            return k, level
    return None, None


def main() -> int:
    manifest = json.loads((OUT / "trace_manifest.json").read_text(encoding="utf-8"))
    stage_rows = {}
    with (OUT / "stage_table.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            stage_rows[int(row["cell_index"])] = row

    table = []
    for item in manifest["traces"]:
        data = load_trace(HERE / item["file"])
        t, current, voltage, temp = data["t"], data["i"], data["v"], data["temp"]
        qc, qd = np.maximum.accumulate(data["qc"]), np.maximum.accumulate(data["qd"])
        qc_end = float(qc[-1])
        qd_end = float(qd[-1]) if qd[-1] > 0 else float("nan")

        start = first_sustained(current > FAST_CURRENT, 3)
        if start is None:
            print(f"cell {item['cell']} cycle {item['cycle']}: no fast charge segment")
            continue
        plateau = float(np.median(current[start : start + 40]))
        rest = first_sustained(current < REST_CURRENT, 10, start)
        v_limit = first_sustained((voltage >= V_LIMIT), 5, start)
        scan_end = (v_limit + 6) if v_limit is not None else (rest if rest is not None else len(current))
        switch, second_level = find_rate_switch(t, current, start, scan_end, rest)
        discharge = first_sustained(current < -1.0, 3, start)
        charge_end = None
        if discharge is not None:
            charged = np.flatnonzero(current[:discharge] > 0.02)
            charge_end = int(charged[-1]) if charged.size else None

        def soc(index: int | None, basis: float) -> float | None:
            return None if index is None else round(100.0 * qc[index] / basis, 2)

        policy = stage_rows[item["cell"]]["policy"]
        row = {
            "cell": item["cell"],
            "stage": item["stage"],
            "cycle": item["cycle"],
            "policy": policy,
            "label_percent": label_percent(policy),
            "first_plateau_a": round(plateau, 3),
            "second_plateau_a": None if second_level is None else round(second_level, 3),
            "soc_rate_switch_qc": soc(switch, qc_end),
            "soc_rate_switch_qd": soc(switch, qd_end) if qd_end == qd_end else None,
            "soc_rate_switch_nom": soc(switch, NOMINAL_AH),
            "qc_at_switch_ah": None if switch is None else round(float(qc[switch]), 4),
            "soc_charge_rest_qc": soc(rest, qc_end),
            "soc_voltage_limit_qc": soc(v_limit, qc_end),
            "soc_charge_end_qc": soc(charge_end, qc_end),
            "time_above_3p5a_min": None if rest is None else round(float(t[rest] - t[start]), 3),
            "cc_phase_min": round(float(t[v_limit] - t[start]), 3) if v_limit is not None else None,
            "cv_duration_min": (
                None if (v_limit is None or charge_end is None) else round(float(t[charge_end] - t[v_limit]), 3)
            ),
            "tavg_fast_c": round(float(np.mean(temp[start : rest if rest else len(temp)])), 2),
            "qc_end_ah": round(qc_end, 4),
            "qd_end_ah": None if qd_end != qd_end else round(qd_end, 4),
        }
        bases = [row["soc_rate_switch_qc"], row["soc_rate_switch_qd"], row["soc_rate_switch_nom"]]
        bases = [b for b in bases if b is not None]
        row["soc_basis_spread_points"] = round(max(bases) - min(bases), 2) if bases else None
        table.append(row)

    fieldnames = list(table[0].keys())
    with (OUT / "soc_stage_table.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(table)

    bol_checks = []
    for row in table:
        if row["stage"] != "BOL" or row["label_percent"] is None:
            continue
        has_switch = row["second_plateau_a"] is not None
        measured = row["soc_rate_switch_qc"] if has_switch else row["soc_charge_rest_qc"]
        bol_checks.append(
            {
                "cell": row["cell"],
                "policy": row["policy"],
                "label_percent": row["label_percent"],
                "mechanism": "rate_switch" if has_switch else "fast_phase_end",
                "measured_soc_pct": measured,
                "delta_points": None if measured is None else round(measured - row["label_percent"], 2),
            }
        )
    deltas = [abs(c["delta_points"]) for c in bol_checks if c["delta_points"] is not None]

    switch_charge = {}
    for cell in sorted({row["cell"] for row in table}):
        values = [row["qc_at_switch_ah"] for row in table if row["cell"] == cell and row["qc_at_switch_ah"] is not None]
        switch_charge[str(cell)] = {
            "values_ah": values,
            "max_deviation_ah": round(max(values) - min(values), 4) if len(values) > 1 else 0.0,
        }

    collapse = {}
    for cell in sorted({row["cell"] for row in table}):
        rows = {row["stage"]: row for row in table if row["cell"] == cell}
        bol, eol = rows.get("BOL"), rows.get("EOL")
        if not bol or not eol:
            continue
        collapse[str(cell)] = {
            "policy": bol["policy"],
            "voltage_limit_soc_bol": bol["soc_voltage_limit_qc"],
            "voltage_limit_soc_eol": eol["soc_voltage_limit_qc"],
            "delta_points": round(eol["soc_voltage_limit_qc"] - bol["soc_voltage_limit_qc"], 2),
            "rate_switch_bol": bol["soc_rate_switch_qc"],
            "rate_switch_eol": eol["soc_rate_switch_qc"],
        }

    stats = {
        "traces": len(table),
        "soc_definition": "reconstructed: Qc/Qc_end during charge; 0% assumed at charge start; not measured SoC",
        "label_check_bol": bol_checks,
        "label_check_bol_median_abs_delta_points": float(np.median(deltas)) if deltas else None,
        "label_check_bol_verified_within_2_points": sum(1 for d in deltas if d <= 2.0),
        "switch_charge_constant_ah": switch_charge,
        "fast_phase_collapse": collapse,
        "voltage_limit_soc_by_stage": {
            f"cell{row['cell']}_{row['stage']}": row["soc_voltage_limit_qc"] for row in table
        },
        "time_above_3p5a_by_stage": {f"cell{row['cell']}_{row['stage']}": row["time_above_3p5a_min"] for row in table},
        "cv_duration_by_stage": {f"cell{row['cell']}_{row['stage']}": row["cv_duration_min"] for row in table},
        "soc_basis_spread_max_points": max(
            row["soc_basis_spread_points"] for row in table if row["soc_basis_spread_points"] is not None
        ),
        "notes": [
            "At BOL the label percentage matches the rate switch (Qc basis) within ~1 point; when both rates are equal it matches the end of the fast phase.",
            "The switch occurs at a constant absolute charge (Ah) across stages, so protocol percentages are referenced to a fixed capacity, not to remaining capacity.",
            "At MOL/EOL the cell reaches 3.6 V during the fast phase, after which current tapers at constant voltage: the protocol is no longer executed as designed.",
            "No SoC ground truth exists in this dataset; denominators (Qc vs Qd vs 1.1 Ah) differ, see soc_basis_spread_max_points.",
        ],
    }
    (OUT / "soc_stats.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(stats, indent=2))

    header = (
        f"{'cell':>4} {'stage':>4} {'cyc':>5} {'1stA':>5} {'2ndA':>6} {'switch%':>8} {'Ah@sw':>6} "
        f"{'fastend%':>9} {'Vlim%':>7} {'>3.5A':>6} {'CV':>6}"
    )
    print(header)
    for row in table:
        print(
            f"{row['cell']:>4} {row['stage']:>4} {row['cycle']:>5} {row['first_plateau_a']:>5.1f} "
            f"{str(row['second_plateau_a']):>6} {str(row['soc_rate_switch_qc']):>8} {str(row['qc_at_switch_ah']):>6} "
            f"{str(row['soc_charge_rest_qc']):>9} {str(row['soc_voltage_limit_qc']):>7} "
            f"{str(row['time_above_3p5a_min']):>6} {str(row['cv_duration_min']):>6}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
