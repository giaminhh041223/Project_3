"""Recompute every number quoted in the final report's cell-level extension chapter.

Reads committed CSV extracts only (stdlib, no engine code):
  v3_spike/out/cells_summary.csv   Severson batch 2018-02-20, per-cycle summary (from MAT sha256 3487db50...)
  v3/data/isu_rpt_summary.csv      ISU-ILCC, per-cell RPT summary
  v3/data/oxford_rpt_capacity.csv  Oxford, per-cell 1C characterisation capacity

    python report/cell_extension_numbers.py

Severson EOL definitions (first cycle below threshold):
  D1  SoH = Q / 1.1 Ah (nominal)
  D2  SoH = Q / mean(Q at cycles 1..3)
"""
from __future__ import annotations

import csv
import hashlib
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "severson": ROOT / "v3_spike/out/cells_summary.csv",
    "isu": ROOT / "v3/data/isu_rpt_summary.csv",
    "oxford": ROOT / "v3/data/oxford_rpt_capacity.csv",
}


def rows(name):
    with FILES[name].open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def eol(cycles: list[tuple[int, float]], ref: float, thr: float):
    return next((c for c, q in cycles if q / ref < thr), None)


def severson() -> dict:
    cells = defaultdict(list)
    for r in rows("severson"):
        cells[r["cell_index"]].append((int(r["cycle"]), float(r["qdischarge"])))
    d1, d2, d1_85, d2_85 = {}, {}, {}, {}
    for cid, cyc in cells.items():
        cyc.sort()
        ref3 = statistics.mean(q for c, q in cyc if c <= 3)
        d1[cid], d2[cid] = eol(cyc, 1.1, 0.80), eol(cyc, ref3, 0.80)
        d1_85[cid], d2_85[cid] = eol(cyc, 1.1, 0.85), eol(cyc, ref3, 0.85)
    both = [c for c in cells if d1[c] is not None and d2[c] is not None]
    shift = [abs(d1[c] - d2[c]) for c in both]
    out = {"cells": len(cells), "cellsReachingEOL_D1_and_D2": len(both),
           "D1vsD2_medianShift": statistics.median(shift), "D1vsD2_maxShift": max(shift)}
    for name, lo, hi in (("D1", d1, d1_85), ("D2", d2, d2_85)):
        thr = [lo[c] - hi[c] for c in cells if lo[c] is not None and hi[c] is not None]
        out[f"thr085vs080_{name}"] = {"cells": len(thr), "medianShift": statistics.median(thr)}
    return out


def isu() -> dict:
    r = rows("isu")
    n = [int(x["n_rpt"]) for x in r]
    return {"cells": len(r), "rptMin": min(n), "rptMax": max(n), "rptMedian": statistics.median(n),
            "fadeC5Median_pct": round(statistics.median(float(x["fade_pct"]) for x in r), 2)}


def oxford() -> dict:
    r = rows("oxford")
    return {"cells": len({x["cell"] for x in r}), "characterisationRows": len(r)}


if __name__ == "__main__":
    for name, path in FILES.items():
        print(f"{name}: {path.relative_to(ROOT).as_posix()} sha256 {hashlib.sha256(path.read_bytes()).hexdigest()[:16]}...")
    for name, fn in (("severson", severson), ("isu", isu), ("oxford", oxford)):
        print(name, fn())
