"""Extract Tier A (1C characterization) capacity from the Oxford dataset.

Dataset: Oxford Battery Degradation Dataset 1 (ODbL-1.0 / DbCL-1.0), 8 Kokam
SLPB533459H4 740 mAh pouch cells, 40 C chamber, characterization every 100 drive
cycles: 1C charge/discharge (740 mA) + pseudo-OCV (40 mA), each with t/v/q/T.

This script reads the MATLAB v5 file (scipy, no h5py), verifies its SHA-256 and
writes one row per (cell, characterization cycle) plus a per-cell summary.

Usage:
  python v3/analysis/extract_oxford_rpt.py --mat <path> --out v3/data/oxford_rpt_capacity.csv

Read-only on the dataset; writes only the CSV.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
from pathlib import Path

import numpy as np
import scipy.io as sio

EXPECTED_SHA = "a8f0b928f4ea77d7ba98b97194b78cc77336f2338fee8b57573d043f0cf26781"
CELL_RE = re.compile(r"^Cell([1-8])$")
CYC_RE = re.compile(r"^cyc(\d{4})$")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mat", default=r"D:\Project_3\external\data_src\oxford_v1\full\Oxford_Battery_Degradation_Dataset_1.mat")
    ap.add_argument("--out", default="v3/data/oxford_rpt_capacity.csv")
    args = ap.parse_args()
    mat = Path(args.mat)
    digest = sha256(mat)
    if digest != EXPECTED_SHA:
        raise SystemExit(f"SHA-256 mismatch: {digest} != {EXPECTED_SHA}")

    rows: list[dict] = []
    for i in range(1, 9):
        cell = sio.loadmat(mat, variable_names=[f"Cell{i}"], struct_as_record=False, squeeze_me=True)[f"Cell{i}"]
        for field in sorted((f for f in cell._fieldnames if CYC_RE.match(f)), key=lambda f: int(CYC_RE.match(f).group(1))):
            seg = getattr(cell, field).C1dc
            q = np.asarray(seg.q).ravel()
            T = np.asarray(seg.T).ravel()
            cap = float(np.nanmax(np.abs(q)))
            rows.append({
                "cell": i,
                "char_cycle": int(CYC_RE.match(field).group(1)),
                "capacity_mah_1c": round(cap, 3),
                "temp_min_c": round(float(np.nanmin(T)), 2),
                "temp_max_c": round(float(np.nanmax(T)), 2),
                "source": mat.name,
                "sha256": digest,
            })

    out = Path(args.out)
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # per-cell summary printed for the report
    print("cell,n_char,cap_first_mah,cap_last_mah,eol80_char_cycle,fade_pct")
    for i in range(1, 9):
        sub = [r for r in rows if r["cell"] == i]
        c0 = sub[0]["capacity_mah_1c"]
        cl = sub[-1]["capacity_mah_1c"]
        eol = next((r["char_cycle"] for r in sub if r["capacity_mah_1c"] < 0.8 * c0), -1)
        print(f"{i},{len(sub)},{c0:.1f},{cl:.1f},{eol},{(c0 - cl) / c0 * 100:.1f}")
    print(f"wrote {out} ({len(rows)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
