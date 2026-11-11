"""Stage-wise SoH description for the Severson 2018-02-20 batch (47 cells).

Exploratory spike only: descriptive numbers under two explicit SoH definitions.
  D1 nominal-threshold: SoH_k = Q_k / 1.1 Ah   (the 80% EOL rule used to derive cycle_life)
  D2 reference-ratio:   SoH_k = Q_k / Q_1       (common lab convention; reference cycle = 1)

Outputs out/stage_table.csv (one row per cell) and out/stage_stats.json.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from statistics import median

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
NOMINAL_AH = 1.1
EOL_FRACTION = 0.8
MOL_FRACTION = 0.9


def slope_per_100(cycles: np.ndarray, y: np.ndarray) -> float | None:
    if len(cycles) < 3:
        return None
    return float(np.polyfit(cycles, y, 1)[0] * 100.0)


def first_below(cycles: np.ndarray, y: np.ndarray, threshold: float) -> int | None:
    hits = cycles[y < threshold]
    return int(hits[0]) if hits.size else None


def main() -> int:
    rows: dict[int, list[dict]] = {}
    with (OUT / "cells_summary.csv").open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            rows.setdefault(int(row["cell_index"]), []).append(row)
    meta = json.loads((OUT / "meta.json").read_text(encoding="utf-8"))
    meta_cells = {cell["cell_index"]: cell for cell in meta["cells"]}

    table = []
    for index in sorted(rows):
        data = sorted(rows[index], key=lambda r: int(r["cycle"]))
        cycles = np.array([int(r["cycle"]) for r in data], dtype=float)
        q = np.array([float(r["qdischarge"]) for r in data], dtype=float)
        chargetime = np.array([float(r["chargetime_min"]) for r in data], dtype=float)
        tavg = np.array([float(r["tavg_c"]) for r in data], dtype=float)
        valid = np.isfinite(q) & (q > 0)
        cycles, q = cycles[valid], q[valid]
        q1 = float(q[0])
        soh_nom = q / NOMINAL_AH
        soh_ref = q / q1

        c80_nom = first_below(cycles, soh_nom, EOL_FRACTION)
        c80_ref = first_below(cycles, soh_ref, EOL_FRACTION)
        c90_ref = first_below(cycles, soh_ref, MOL_FRACTION)

        early = (cycles >= 10) & (cycles <= 100)
        end_cycle = c80_nom if c80_nom is not None else int(cycles[-1])
        late = (cycles <= end_cycle) & (cycles > end_cycle - 100)
        r_early = slope_per_100(cycles[early], soh_ref[early]) if early.sum() >= 3 else None
        r_late = slope_per_100(cycles[late], soh_ref[late]) if late.sum() >= 3 else None
        # early fade is often ~0 or slightly positive, so acceleration uses magnitudes with a
        # stated floor of 0.1 %/100 cycles for the early denominator
        accel = (
            abs(r_late) / max(abs(r_early), 0.001)
            if (r_early is not None and r_late is not None and r_late < 0)
            else None
        )
        provided_life = meta_cells[index]["cycle_life"]
        provided_life = None if np.isnan(provided_life) else provided_life

        def soh_at(target: int) -> float | None:
            hit = np.where(cycles == target)[0]
            return float(soh_ref[hit[0]]) if hit.size else None

        head = slice(0, min(50, len(chargetime)))
        tail = slice(max(0, len(chargetime) - 50), len(chargetime))
        table.append(
            {
                "cell_index": index,
                "channel": meta_cells[index]["channel"],
                "policy": meta_cells[index]["policy"],
                "provided_cycle_life": provided_life,
                "summary_rows": int(len(cycles)),
                "data_truncated_before_eol": bool(c80_nom is None),
                "q1_ah": round(q1, 6),
                "q_last_ah": round(float(q[-1]), 6),
                "soh_last_ref": round(float(soh_ref[-1]), 4),
                "cycle_at_90_ref": c90_ref,
                "cycle_at_80_nom": c80_nom,
                "cycle_at_80_ref": c80_ref,
                "delta_cycles_80_nom_vs_ref": (None if (c80_nom is None or c80_ref is None) else c80_nom - c80_ref),
                "soh_at_100": soh_at(100),
                "soh_at_200": soh_at(200),
                "soh_at_400": soh_at(400),
                "fade_early_per100": r_early,
                "fade_late_per100": r_late,
                "fade_accel_mag": accel,
                "chargetime_bol_min": round(float(np.mean(chargetime[head])), 3),
                "chargetime_eol_min": round(float(np.mean(chargetime[tail])), 3),
                "tavg_mean_c": round(float(np.mean(tavg)), 2),
            }
        )

    fieldnames = list(table[0].keys())
    with (OUT / "stage_table.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(table)

    def col(name: str) -> list[float]:
        return [r[name] for r in table if isinstance(r[name], (int, float))]

    def q(values: list[float], pct: float) -> float | None:
        return float(np.percentile(values, pct)) if values else None

    reached = [r for r in table if r["cycle_at_80_nom"] is not None]
    diversion = [abs(r["delta_cycles_80_nom_vs_ref"]) for r in reached if r["delta_cycles_80_nom_vs_ref"] is not None]
    lives = [r["provided_cycle_life"] for r in table if r["provided_cycle_life"] is not None]
    accel = [r["fade_accel_mag"] for r in table if r["fade_accel_mag"] is not None]
    stats = {
        "cells": len(table),
        "cells_with_defined_cycle_life": len(lives),
        "cells_without_cycle_life": sorted(r["cell_index"] for r in table if r["provided_cycle_life"] is None),
        "cells_reaching_80pct_nominal_in_data": len(reached),
        "provided_cycle_life": {
            "min": min(lives),
            "median": median(lives),
            "max": max(lives),
        },
        "cycle_at_80_nom": {
            "min": min(r["cycle_at_80_nom"] for r in reached),
            "median": median(r["cycle_at_80_nom"] for r in reached),
            "max": max(r["cycle_at_80_nom"] for r in reached),
        },
        "cycle_at_90_ref": {
            "n": len([r for r in table if r["cycle_at_90_ref"] is not None]),
            "median": median([r["cycle_at_90_ref"] for r in table if r["cycle_at_90_ref"] is not None]),
        },
        "definition_gap_cycles_80_nom_vs_ref": {
            "n": len(diversion),
            "median_abs": median(diversion) if diversion else None,
            "max_abs": max(diversion) if diversion else None,
        },
        "soh_at_cycle": {
            "100": {"n": len(col("soh_at_100")), "p10": q(col("soh_at_100"), 10), "median": q(col("soh_at_100"), 50), "p90": q(col("soh_at_100"), 90)},
            "200": {"n": len(col("soh_at_200")), "p10": q(col("soh_at_200"), 10), "median": q(col("soh_at_200"), 50), "p90": q(col("soh_at_200"), 90)},
            "400": {"n": len(col("soh_at_400")), "p10": q(col("soh_at_400"), 10), "median": q(col("soh_at_400"), 50), "p90": q(col("soh_at_400"), 90)},
        },
        "fade_per100_cycles": {
            "early_median": median(col("fade_early_per100")),
            "late_median": median([r["fade_late_per100"] for r in table if r["fade_late_per100"] is not None]),
            "accel_mag_median": median(accel) if accel else None,
            "accel_mag_p10": q(accel, 10),
            "accel_mag_p90": q(accel, 90),
            "accel_definition": "|late slope| / max(|early slope|, 0.001); slopes in SoH per 100 cycles",
        },
        "protocol_stability": {
            "chargetime_bol_median_min": median(col("chargetime_bol_min")),
            "chargetime_eol_median_min": median(col("chargetime_eol_min")),
            "chargetime_abs_delta_median_min": median(
                [abs(r["chargetime_eol_min"] - r["chargetime_bol_min"]) for r in table]
            ),
        },
        "policies_distinct": len({r["policy"] for r in table}),
        "notes": [
            "SoH_ref uses cycle 1 as reference; the provided cycle_life uses 80% of 1.1 Ah (definition D1).",
            "Cells whose data stops before 80% are flagged truncated; their late fade uses the last 100 cycles.",
            "This file is descriptive; it is not a benchmark and produces no v3 claim.",
        ],
    }
    (OUT / "stage_stats.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(stats, indent=2))

    for index in (min(rows), sorted(rows)[len(rows) // 2], max(rows)):
        entry = next(r for r in table if r["cell_index"] == index)
        life = entry["provided_cycle_life"]
        life_text = "n/a" if life is None else f"{life:.0f}"
        print(
            f"cell {index:2d} ch={entry['channel']} policy={entry['policy']} "
            f"life={life_text} c80nom={entry['cycle_at_80_nom']} "
            f"soh@100={entry['soh_at_100']} soh@400={entry['soh_at_400']} "
            f"fade_early={entry['fade_early_per100']} fade_late={entry['fade_late_per100']} "
            f"accel={entry['fade_accel_mag']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
