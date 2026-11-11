"""SoC reconstruction audit (DEC-V3-006): OCV-lookup vs coulomb count.

For each Oxford cell and three characterisations (first/middle/last) this compares
the SoC obtained by integrating current inside a 1C discharge (C1dc) with the SoC
obtained by looking the measured voltage up on the pseudo-OCV curve (OCVdc, 40 mA)
measured on the same cell at the same age.

It measures *method disagreement*, not SoC error: there is no BMS or ground truth.

Output: v3/data/oxford_soc_audit.csv (one row per cell/characterisation).

Usage: python v3/analysis/soc_reconstruction_audit.py [--mat ...] [--out ...]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
from pathlib import Path

import numpy as np
import scipy.io as sio

EXPECTED_SHA = "a8f0b928f4ea77d7ba98b97194b78cc77336f2338fee8b57573d043f0cf26781"
ALPHA = str(Path(os.environ.get("BEV_DATA_ROOT", r"D:\\Project_3")) / "external" / "data_src" / "oxford_v1" / "full" / "Oxford_Battery_Degradation_Dataset_1.mat")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ocv_curve(seg) -> tuple[np.ndarray, np.ndarray]:
    q = np.abs(np.asarray(seg.q, dtype=float).ravel())
    v = np.asarray(seg.v, dtype=float).ravel()
    soc = q / q.max()
    order = np.argsort(v)
    v, soc = v[order], soc[order]
    # average duplicate voltages so interp is single-valued
    uniq_v, inv = np.unique(v, return_inverse=True)
    sums = np.zeros(uniq_v.size)
    counts = np.zeros(uniq_v.size)
    np.add.at(sums, inv, soc)
    np.add.at(counts, inv, 1)
    return uniq_v, sums / counts


def row_for(cell: int, cyc: str, dc, ocv) -> dict:
    v_ocv, soc_ocv = ocv_curve(ocv)
    q = np.abs(np.asarray(dc.q, dtype=float).ravel())
    v = np.asarray(dc.v, dtype=float).ravel()
    soc_cc = q / q.max()
    mask = (v >= v_ocv[0]) & (v <= v_ocv[-1]) & np.isfinite(v)
    est = np.interp(v[mask], v_ocv, soc_ocv)
    delta = est - soc_cc[mask]
    absd = np.abs(delta) * 100
    # voltage gap at SoC 50% (both curves)
    def v_at(soc_arr, v_arr, target=0.5):
        order = np.argsort(soc_arr)
        return float(np.interp(target, soc_arr[order], v_arr[order]))
    v1c_50 = v_at(soc_cc, v)
    vocv_50 = v_at(soc_ocv, v_ocv)
    return {
        "cell": cell, "char_cycle": int(cyc), "n_points": int(mask.sum()),
        "median_abs_delta_pct": round(float(np.median(absd)), 2),
        "p90_abs_delta_pct": round(float(np.percentile(absd, 90)), 2),
        "max_abs_delta_pct": round(float(absd.max()), 2),
        "v_1c_at_50_pct": round(v1c_50, 4),
        "v_ocv_at_50_pct": round(vocv_50, 4),
        "v_gap_at_50_pct_mv": round((v1c_50 - vocv_50) * 1000, 1),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mat", default=ALPHA)
    ap.add_argument("--out", default="v3/data/oxford_soc_audit.csv")
    args = ap.parse_args()
    mat = Path(args.mat)
    if sha256(mat) != EXPECTED_SHA:
        raise SystemExit("dataset SHA-256 mismatch")

    rows = []
    for i in range(1, 9):
        cell = sio.loadmat(mat, variable_names=[f"Cell{i}"], struct_as_record=False, squeeze_me=True)[f"Cell{i}"]
        cycs = sorted((f for f in cell._fieldnames if re.fullmatch(r"cyc\d{4}", f)), key=lambda f: int(f[3:]))
        picks = [cycs[0], cycs[len(cycs) // 2], cycs[-1]]
        for f in picks:
            seg = getattr(cell, f)
            rows.append(row_for(i, f[3:], seg.C1dc, seg.OCVdc))

    out = Path(args.out)
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    med = sorted(r["median_abs_delta_pct"] for r in rows)
    print(f"rows={len(rows)} median_of_medians={med[len(med)//2]:.2f} pct-points")
    print(f"worst median={med[-1]:.2f} best={med[0]:.2f}")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
