"""Verify W1.2 import coverage: fail when a declared import is silently omitted.

``verify_subsets.py`` can only compare the import map with a hard-coded key set,
so it cannot notice when an upstream module starts importing something we do not
pin.  This verifier recomputes coverage from the pinned files with the same
version-aware logic as ``audit_imports.py`` and fails when:

- the classification counts differ from ``import_coverage.json``;
- a declared import is ``absent`` without a written reason;
- an ``alias_version`` gap lost its pinned file or its note;
- the dangling-restriction profile changed.

``--self-test`` mutates the coverage in memory and requires the checks to fail,
so a vacuous pass is visible.  Re-run ``audit_imports.py --write`` after adding a
pin, then fill the reason.
"""

from __future__ import annotations

import copy
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import audit_imports as audit

TBOX = Path(__file__).resolve().parent


def evaluate(best: dict, dangle: dict, cov: dict) -> list[str]:
    failures: list[str] = []
    counts = Counter(v["status"] for v in best.values())

    want = {k: int(v) for k, v in cov["counts"].items()}
    keys = set(want) | set(counts)
    got = {k: counts.get(k, 0) for k in keys}
    expected = {k: want.get(k, 0) for k in keys}
    if got != expected:
        failures.append(f"coverage counts {got} != file {expected}")

    absent_now = sorted(k for k, v in best.items() if v["status"] == "absent")
    absent_cov = sorted(row["iri"] for row in cov["absent"])
    if absent_now != absent_cov:
        failures.append(f"absent set drifted: only-now={sorted(set(absent_now) - set(absent_cov))} only-file={sorted(set(absent_cov) - set(absent_now))}")
    for row in cov["absent"]:
        if not str(row.get("reason", "")).strip() or row["reason"] == "TODO":
            failures.append(f"absent import without reason: {row['iri']}")

    gaps_now = {k: v["file"] for k, v in best.items() if v["status"] == "alias_version"}
    gaps_cov = {row["iri"]: row["pinnedFile"] for row in cov["aliasVersion"]}
    if gaps_now != gaps_cov:
        failures.append(f"alias_version drifted: now={sorted(gaps_now)} file={sorted(gaps_cov)}")
    for row in cov["aliasVersion"]:
        if not str(row.get("note", "")).strip():
            failures.append(f"alias_version without note: {row['iri']}")

    exact_now = {k: v["file"] for k, v in best.items() if v["status"] == "alias_exact"}
    exact_cov = {row["iri"]: row["pinnedFile"] for row in cov["aliasExact"]}
    if exact_now != exact_cov:
        failures.append(f"alias_exact drifted: now={sorted(exact_now)} file={sorted(exact_cov)}")

    if dangle["total"] != cov["dangling"]["total"] or dangle["byKind"] != cov["dangling"]["byKind"]:
        failures.append(f"dangling profile {dangle['total']}/{dangle['byKind']} != file {cov['dangling']['total']}/{cov['dangling']['byKind']}")
    return failures


def main() -> int:
    rows, best = audit.collect()
    dangle = audit.dangling(audit.SUBSET)
    cov = json.loads((TBOX / "import_coverage.json").read_text(encoding="utf-8"))
    failures = evaluate(best, dangle, cov)

    if "--self-test" in sys.argv:
        mutated = copy.deepcopy(cov)
        mutated["absent"] = mutated["absent"][:-1]
        mutated["counts"]["mapped"] = int(mutated["counts"]["mapped"]) + 1
        probe = evaluate(best, dangle, mutated)
        ok = len(probe) >= 2
        print(f"self-test mutation detected: {ok} ({len(probe)} failures)")
        if not ok:
            failures.append("self-test failed: mutation was not detected")

    counts = Counter(v["status"] for v in best.values())
    print(f"declared unique: {len(best)}; status: {dict(counts)}")
    print(f"alias_version gaps: {counts.get('alias_version', 0)}; absent documented: {len(cov['absent'])}")
    print(f"dangling: {dangle['total']} {dangle['byKind']}")
    print(f"Failures: {len(failures)}")
    for item in failures:
        print(" -", item)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
