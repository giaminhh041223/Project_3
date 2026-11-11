"""Summarise the ISU-ILCC RPT archive without unpacking the whole 929 MB zip.

Each `RPT_json/Release */<cell>.json` is a double-encoded JSON string whose first
key is `capacity_discharge_C_5` (the capacity used for the published fade plots),
followed by C/2, charge capacities, QV curves and `start_stop_time`.  The QV
arrays make each file ~5-70 MB, so this script reads only the head of each member
and extracts the C/5 capacity array by scanning to the matching bracket.

Output: v3/data/isu_rpt_summary.csv (one row per cell).

Usage: python v3/analysis/summarize_isu_rpt.py [--zip <path>] [--out <csv>]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import zipfile
from pathlib import Path

KEY = "capacity_discharge_C_5"


def head_capacity(raw: bytes, key: str = KEY) -> list[float | None]:
    """Capacities in RPT-slot order. A missing RPT is stored upstream as `[]` and is
    returned as None, so the array must be closed by bracket depth, not at the first `]`."""
    text = raw.decode("utf-8", "ignore")
    i = text.find(key)
    b = text.find("[", i) if i >= 0 else -1
    if b < 0:
        return []
    depth = 0
    for e in range(b, len(text)):
        depth += (text[e] == "[") - (text[e] == "]")
        if depth == 0:
            return [x if isinstance(x, (int, float)) else None for x in json.loads(text[b : e + 1])]
    return []  # array not closed within the bytes read


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", default=str(Path(os.environ.get("BEV_DATA_ROOT", r"D:\Project_3")) / "external" / "data_src" / "isu_ilcc" / "RPT_json.zip"))
    ap.add_argument("--out", default="v3/data/isu_rpt_summary.csv")
    args = ap.parse_args()
    digest = hashlib.sha256(Path(args.zip).read_bytes()).hexdigest()
    if digest != "3d72b176789b07d9547ad6fda4c2531f276a6fd039a36ed407051c1cf9563072":
        raise SystemExit(f"RPT_json.zip SHA-256 mismatch: {digest}")
    z = zipfile.ZipFile(args.zip)
    members = sorted(n for n in z.namelist() if n.endswith(".json"))
    rows = []
    for name in members:
        cell = Path(name).stem
        release = name.split("/")[1] if "/" in name else ""
        with z.open(name) as f:
            raw = f.read(6 << 20)
        slots = head_capacity(raw)
        caps = [c for c in slots if c is not None]
        if not caps:
            rows.append({"cell": cell, "release": release, "n_slots": len(slots), "n_rpt": 0, "cap_first_ah": "",
                         "cap_last_ah": "", "cap_min_ah": "", "fade_pct": "", "note": "no C/5 capacity found in head"})
            continue
        c0, cl = caps[0], caps[-1]
        rows.append({
            "cell": cell, "release": release, "n_slots": len(slots), "n_rpt": len(caps),
            "cap_first_ah": round(c0, 4), "cap_last_ah": round(cl, 4),
            "cap_min_ah": round(min(caps), 4),
            "fade_pct": round((c0 - cl) / c0 * 100, 2) if c0 else "",
            "note": "",
        })
    out = Path(args.out)
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    ok = [r for r in rows if r["n_rpt"]]
    print(f"cells={len(rows)} parsed={len(ok)} with_missing_slot={sum(r['n_slots'] != r['n_rpt'] for r in rows)}")
    if ok:
        n = [r["n_slots"] for r in ok]
        print(f"n_slots min/median/max={min(n)}/{sorted(n)[len(n)//2]}/{max(n)}")
        n = [r["n_rpt"] for r in ok]
        f0 = [r["cap_first_ah"] for r in ok]
        print(f"n_rpt min/median/max={min(n)}/{sorted(n)[len(n)//2]}/{max(n)}")
        print(f"cap_first_ah min/median/max={min(f0)}/{sorted(f0)[len(f0)//2]}/{max(f0)}")
        print(f"fade_pct median={sorted(r['fade_pct'] for r in ok)[len(ok)//2]}")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
