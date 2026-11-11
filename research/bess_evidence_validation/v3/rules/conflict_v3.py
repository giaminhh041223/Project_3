"""V3.3 — conflict rule: two assessments disagree beyond tolerance?

The rule never runs on top of a non-comparable or insufficient upstream result:
disagreement between incomparable claims is not a conflict (invariant #3 of the
branch: "khác không phải mâu thuẫn").
"""

from __future__ import annotations

from v3.rules import policy as pol


def resolve(result_a: dict, result_b: dict, same_cell: bool = True,
            policy: dict | None = None) -> dict:
    used = policy or pol.load_policy()
    tol = used["conflict"]["absoluteTolerancePctPoints"]
    base = {"ruleId": "V3.3-conflict", "policyId": used["policyId"], "definitionId": "DEC-V3-002"}

    if not same_cell:
        return {**base, "status": "abstain", "conflict": False, "reason": "CELL_MISMATCH"}
    bad = [r["status"] for r in (result_a, result_b)
           if r["status"] in {"not_comparable", "insufficient_evidence"}]
    if bad:
        return {**base, "status": "abstain", "conflict": False, "reason": "UPSTREAM_ABSTAIN"}

    delta = abs(result_a["measuredFadePct"] - result_b["measuredFadePct"])
    conflict = delta > tol
    return {
        **base,
        "status": "conflict" if conflict else "consistent",
        "conflict": conflict,
        "deltaPctPoints": round(delta, 4),
        "tolerancePctPoints": tol,
    }
