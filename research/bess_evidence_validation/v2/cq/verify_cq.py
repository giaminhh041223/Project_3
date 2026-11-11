"""Verify W1.5 CQ register."""

from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "v2" / "cq" / "cq_v2.csv"


def main() -> int:
    rows = list(csv.DictReader(PATH.open(encoding="utf-8-sig", newline="")))
    failures = []
    if len(rows) != 8:
        failures.append(f"expected 8 CQ, got {len(rows)}")
    ids = {r.get("cq_id") for r in rows}
    if ids != {f"CQ{i}" for i in range(1, 9)}:
        failures.append(f"cq_id set mismatch: {sorted(ids)}")
    known_rules = {f"R{i:02d}" for i in range(1, 7)} | {"coverage-policy"}
    for r in rows:
        cid = r.get("cq_id", "?")
        for field in ("question", "rq", "answer_shape", "primary_rules", "implementation", "test", "status"):
            if not r.get(field):
                failures.append(f"{cid}: empty {field}")
        if r.get("status") not in {"MVP", "Target", "Deferred"}:
            failures.append(f"{cid}: bad status")
        scope_text = (r.get("question", "") + " " + r.get("answer_shape", "")).lower()
        for token in ("soc estimate", "soh estimate", "stateofcharge", "stateofhealth"):
            if token in scope_text:
                failures.append(f"{cid}: SoC/SoH estimator scope leak")
        if re.search(r"\brul\b", scope_text):
            failures.append(f"{cid}: RUL estimator scope leak")
        rules = {x.strip() for x in r.get("primary_rules", "").split(",") if x.strip()}
        if not rules or not rules <= known_rules:
            failures.append(f"{cid}: unknown primary_rules {sorted(rules)}")
        impl = r.get("implementation", "").lower()
        if not any(k in impl for k in ("rule:", "planned", "coverage")):
            failures.append(f"{cid}: implementation not rule/planned/coverage")
    for cid in ("CQ7", "CQ8"):
        row = next(r for r in rows if r.get("cq_id") == cid)
        if row.get("status") != "Target":
            failures.append(f"{cid}: must be Target until W2/W6")
    by_id = {r["cq_id"]: r for r in rows}
    if not {"partOf", "status"} <= set(by_id["CQ1"]["answer_shape"].replace(",", " ").split()):
        failures.append("CQ1 missing partOf/status")
    if "safe action" in by_id["CQ6"]["answer_shape"].lower():
        failures.append("CQ6 still has safe action")
    if by_id["CQ7"]["status"] != "Target" or "W2.4" not in by_id["CQ7"]["implementation"]:
        failures.append("CQ7 not Target/W2.4")
    if by_id["CQ8"]["status"] != "Target" or "W5.6" not in by_id["CQ8"]["implementation"] or "W6.8" not in by_id["CQ8"]["implementation"]:
        failures.append("CQ8 not Target/W5.6+W6.8")

    for rq in ("RQ2.1", "RQ2.2", "RQ2.3", "RQ2.4"):
        if not any(rq in r.get("rq", "") for r in rows):
            failures.append(f"missing {rq} coverage")
    print(f"CQ rows: {len(rows)}")
    print(f"Failures: {len(failures)}")
    for f in failures:
        print(" -", f)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
