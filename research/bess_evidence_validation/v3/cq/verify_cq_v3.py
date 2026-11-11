"""Verify the v3 CQ register (V1.5): 6 CQs, each with rule, definition dependency,
data source, implementation and test.

Checks
- exactly 6 rows, unique CQ ids, all rq == RQ3.1 (RQ3.2 closed by DEC-V3-005);
- every row names a planned v3 rule (comparability_v3/fade_v3/conflict_v3/abstain_v3);
- definition dependencies are a subset of D3-1..D3-8;
- data sources exist in `v3/data/register_v3.csv`;
- implementation and test fields are non-empty; status is Planned/Done.

Usage: python v3/cq/verify_cq_v3.py
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from rdflib.plugins.sparql import prepareQuery

ROOT = Path(__file__).resolve().parents[2]
CQ = ROOT / "v3" / "cq" / "cq_v3.csv"
REGISTER = ROOT / "v3" / "data" / "register_v3.csv"
RULES = {"comparability_v3", "fade_v3", "conflict_v3", "abstain_v3", "eol_v3", "resistance_v3"}
DEFS = {f"D3-{i}" for i in range(1, 9)}


def main() -> int:
    rows = list(csv.DictReader(CQ.open(encoding="utf-8", newline="")))
    sources = {r["source_id"] for r in csv.DictReader(REGISTER.open(encoding="utf-8", newline=""))}
    failures: list[str] = []
    if len(rows) != 6:
        failures.append(f"expected 6 CQ, got {len(rows)}")
    ids = [r["cq_id"] for r in rows]
    if len(set(ids)) != len(ids):
        failures.append("duplicate cq_id")
    for r in rows:
        cid = r["cq_id"]
        if r["rq"] != "RQ3.1":
            failures.append(f"{cid}: rq must be RQ3.1 (RQ3.2 closed)")
        if not any(rule in r["primary_rules"] for rule in RULES):
            failures.append(f"{cid}: no planned v3 rule named")
        deps = {d.strip() for d in r["definition_dependency"].split(",")}
        if not deps <= DEFS:
            failures.append(f"{cid}: unknown definition dependency {sorted(deps - DEFS)}")
        for src in (s.strip() for s in re.split(r"[;,]", r["data_source"])):
            if src and src not in sources:
                failures.append(f"{cid}: data source not in register: {src}")
        if not r["implementation"].strip() or not r["test"].strip():
            failures.append(f"{cid}: missing implementation/test")
        impl = r["implementation"].split(":", 1)[-1].split(" ")[0].strip()
        qpath = ROOT / impl if impl.startswith("v3/") else None
        if qpath is not None and not qpath.exists():
            failures.append(f"{cid}: implementation path missing: {impl}")
        if r["status"] not in {"Planned", "Done"}:
            failures.append(f"{cid}: invalid status {r['status']}")
    for q in sorted((ROOT / "v3" / "cq" / "queries").glob("*.rq")):
        try:
            prepareQuery(q.read_text(encoding="utf-8"))
        except Exception as exc:
            failures.append(f"{q.name}: SPARQL parse error {exc}")
    print(f"cq={len(rows)} ids={ids} queries={len(list((ROOT / 'v3' / 'cq' / 'queries').glob('*.rq')))}")
    print(f"Failures: {len(failures)}")
    for item in failures:
        print(" -", item)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())


