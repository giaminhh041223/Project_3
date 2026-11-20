"""Count levels in ../admissible_sources.csv that have >= 2 independent sources (gate G2a).

Independent = distinct source_group. Two tallies: 'any' counts every row except
NONE/UNVERIFIED; 'strict' counts only FT (text read) and LOCAL (file on disk).
Usage: python count_admissible.py
"""
import csv
from collections import defaultdict
from pathlib import Path

rows = list(csv.DictReader((Path(__file__).parent.parent / "admissible_sources.csv").open(encoding="utf-8")))
levels = defaultdict(lambda: {"any": set(), "strict": set()})
for r in rows:
    lv = levels[(r["group"], r["axis"], r["level"])]
    if r["verification"] not in ("NONE", "UNVERIFIED"):
        lv["any"].add(r["source_group"])
    if r["verification"] in ("FT", "LOCAL"):
        lv["strict"].add(r["source_group"])

for tally in ("any", "strict"):
    print(f"\n[{tally}] levels with >= 2 independent sources")
    for g in ("definition", "condition", "estimation", None, "stratification"):
        # ALL = the G2 gate set; the knee 'stratification' axis (H5 only) is reported apart, not in G2
        keys = [k for k in levels if (k[0] != "stratification" if g is None else k[0] == g)]
        ok = [k for k in keys if len(levels[k][tally]) >= 2]
        print(f"  {g or 'ALL':<11} {len(ok)}/{len(keys)} = {100 * len(ok) / len(keys):.0f}%")
    print("  below 2:", ", ".join(f"{a}={l}({len(levels[(g, a, l)][tally])})" for g, a, l in levels if len(levels[(g, a, l)][tally]) < 2))
