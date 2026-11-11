"""Extract a bounded set of per-cycle V/I traces for the v3.0 SoC spike.

Selection (deterministic): cells 0, 19, 16, 34 (anchor, min/median/max cycle_life)
x cycles BOL=5, MOL=round(life/2), EOL=cycle_at_80_nom-2 from out/stage_table.csv.

Writes:
  out/traces/trace_cell{idx}_cyc{n}.csv   t_min, current_a, voltage_v, temp_c, q_charge_ah, q_discharge_ah, soc_charge_pct, soc_discharge_pct
  out/trace_manifest.json                provenance, selection, field lengths, cross-checks vs summary

SoC columns are reconstructed from the stored cumulative charge/discharge (Ah) with the
assumption that the charge starts at 0 % and the discharge starts at 100 % of that cycle's
capacity. They are NOT measured SoC.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MAT = ROOT / "v2" / "data" / "severson" / "raw" / "2018-02-20_batchdata_updated_struct_errorcorrect.mat"
OUT = HERE / "out"
TRACES = OUT / "traces"
EXPECTED_SHA = "3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845"
CELLS = [0, 19, 16, 34]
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

    selection = []
    for index in CELLS:
        life = stage[index]["provided_cycle_life"]
        c80 = stage[index]["cycle_at_80_nom"]
        life = int(float(life)) if life else None
        c80 = int(float(c80)) if c80 else None
        cycles = {"BOL": 5}
        if life:
            cycles["MOL"] = max(6, round(life * 0.5))
            cycles["EOL"] = max(7, c80 - 2) if c80 else None
        selection.append({"cell": index, "cycles": {k: v for k, v in cycles.items() if v}})

    manifest = {
        "source": {"path": str(MAT.relative_to(ROOT)), "sha256": digest, "bytes": MAT.stat().st_size},
        "selection": selection,
        "units": {"t": "min", "I": "A", "V": "V", "T": "degC", "Qc/Qd": "Ah"},
        "soc_assumption": "charge starts at 0% and discharge at 100% of that cycle's own capacity; reconstructed, not measured",
        "traces": [],
    }

    with h5py.File(MAT, "r") as handle:
        batch = handle["batch"]
        for item in selection:
            index = item["cell"]
            cycles_group = handle[batch["cycles"][index, 0]]
            summary = handle[batch["summary"][index, 0]]
            summary_qc = np.asarray(summary["QCharge"]).ravel()
            summary_qd = np.asarray(summary["QDischarge"]).ravel()
            summary_cycle = np.asarray(summary["cycle"]).ravel()
            for label, cycle_number in item["cycles"].items():
                position = int(np.where(summary_cycle == cycle_number)[0][0])
                data = {}
                lengths = {}
                for field in FIELDS:
                    array = np.asarray(handle[cycles_group[field][position, 0]]).ravel().astype(float)
                    data[field] = array
                    lengths[field] = int(array.size)
                n = min(lengths.values())
                if len({lengths[f] for f in ("I", "V", "T", "t")}) != 1:
                    print(f"cell {index} cycle {cycle_number}: trace length mismatch {lengths}")
                    return 1
                t, current = data["t"][:n], data["I"][:n]
                voltage, temp = data["V"][:n], data["T"][:n]
                qc = np.maximum.accumulate(data["Qc"][:n])
                qd = np.maximum.accumulate(data["Qd"][:n])
                qc_end = float(qc[-1]) or float(summary_qc[position])
                qd_end = float(qd[-1]) or float(summary_qd[position])
                path = TRACES / f"trace_cell{index}_cyc{cycle_number}.csv"
                with path.open("w", encoding="utf-8", newline="") as csv_handle:
                    writer = csv.writer(csv_handle, quoting=csv.QUOTE_MINIMAL)
                    writer.writerow(
                        ["t_min", "current_a", "voltage_v", "temp_c", "q_charge_ah", "q_discharge_ah", "soc_charge_pct", "soc_discharge_pct"]
                    )
                    for k in range(n):
                        writer.writerow(
                            [
                                f"{t[k]:.6f}",
                                f"{current[k]:.5f}",
                                f"{voltage[k]:.5f}",
                                f"{temp[k]:.5f}",
                                f"{qc[k]:.7f}",
                                f"{qd[k]:.7f}",
                                f"{(100.0 * qc[k] / qc_end):.4f}",
                                f"{(100.0 * (1.0 - qd[k] / qd_end)):.4f}" if qd_end else "",
                            ]
                        )
                manifest["traces"].append(
                    {
                        "cell": index,
                        "stage": label,
                        "cycle": cycle_number,
                        "file": str(path.relative_to(HERE)),
                        "rows": n,
                        "field_lengths": lengths,
                        "qc_end": qc_end,
                        "qd_end": qd_end,
                        "summary_qc": float(summary_qc[position]),
                        "summary_qd": float(summary_qd[position]),
                        "qc_check": abs(qc_end - float(summary_qc[position])) < 1e-3,
                        "qd_check": abs(qd_end - float(summary_qd[position])) < 1e-3,
                        "t_end_min": float(t[-1]),
                    }
                )

    failures = [tr for tr in manifest["traces"] if not (tr["qc_check"] and tr["qd_check"])]
    manifest["cross_check"] = {"traces": len(manifest["traces"]), "failures": len(failures)}
    (OUT / "trace_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"traces": len(manifest["traces"]), "cross_check": manifest["cross_check"]}, indent=2))
    for tr in manifest["traces"]:
        print(
            f"cell {tr['cell']:2d} {tr['stage']:3s} cyc={tr['cycle']:4d} rows={tr['rows']:5d} "
            f"Qc={tr['qc_end']:.4f} Qd={tr['qd_end']:.4f} t_end={tr['t_end_min']:.1f} min"
        )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
