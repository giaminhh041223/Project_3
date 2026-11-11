"""Extract capacity fade + EIS summary from the NASA PCoE battery dataset (V5.1 external).

NASA cells (B0005/B0006/B0007/B0018) are 2 Ah 18650s cycled at room temperature:
one 1C discharge per cycle, with periodic EIS (impedance) cycles.  This gives an
external, independent-lab dataset for a *descriptive* comparison only — NASA has
no claim labels, so nothing here is a validation of the v3 benchmark.

Output: v3/data/nasa_cells.csv
"""

from __future__ import annotations

import csv
import hashlib
import os
from pathlib import Path

import numpy as np
import scipy.io as sio

BASE = Path(os.environ.get("BEV_DATA_ROOT", r"D:\Project_3")) / "external" / "data_src" / "nasa_pcoe"
OUT = Path(__file__).resolve().parents[1] / "data" / "nasa_cells.csv"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    expected = {}
    if OUT.exists():
        expected = {r["file"]: r["sha256"] for r in csv.DictReader(OUT.open(encoding="utf-8"))}
    rows = []
    for mat in sorted(BASE.glob("B*.mat")):
        if mat.name in expected and sha256(mat) != expected[mat.name]:
            raise SystemExit(f"SHA-256 mismatch: {mat.name}")

        m = sio.loadmat(mat, squeeze_me=True, struct_as_record=False)
        key = next(k for k in m if not k.startswith("__"))
        b = m[key]
        caps, eis = [], 0
        re_vals, rct_vals = [], []
        for c in np.atleast_1d(b.cycle):
            kind = str(getattr(c, "type", "")).lower()
            if kind == "discharge":
                cap = float(np.asarray(c.data.Capacity).ravel()[0])
                caps.append(cap)
            elif kind == "impedance":
                eis += 1
                re_vals.append(float(np.asarray(c.data.Re).ravel()[0]))
                rct_vals.append(float(np.asarray(c.data.Rct).ravel()[0]))
        if not caps:
            continue
        first, last = caps[0], caps[-1]
        eol = next((i + 1 for i, c in enumerate(caps) if c < 0.8 * first), -1)
        rows.append({
            "cell": key, "file": mat.name, "sha256": sha256(mat),
            "n_discharge": len(caps), "cap_first_ah": round(first, 4), "cap_last_ah": round(last, 4),
            "fade_pct": round((first - last) / first * 100, 2), "eol80_cycle": eol,
            "n_eis": eis,
            "re_first_ohm": round(float(np.median(re_vals[:3])), 5) if re_vals else "",
            "re_last_ohm": round(float(np.median(re_vals[-3:])), 5) if re_vals else "",
            "rct_first_ohm": round(float(np.median(rct_vals[:3])), 5) if rct_vals else "",
            "rct_last_ohm": round(float(np.median(rct_vals[-3:])), 5) if rct_vals else "",
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['cell']}: n={r['n_discharge']} cap {r['cap_first_ah']}->{r['cap_last_ah']} Ah, "
              f"fade {r['fade_pct']}%, EOL80 {r['eol80_cycle']}, EIS {r['n_eis']}")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
