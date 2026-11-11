"""V3.2 — fade / cycle-life rule.

The rule compares a claimed fade (percentage points over a window) with the fade
measured from a frozen trajectory.  Tolerance comes from the policy, not from the
rule.  Tier B evidence can support trajectory claims but not absolute-capacity
claims (D3-7), and a missing endpoint is `insufficient_evidence` — never inferred.
"""

from __future__ import annotations

from v3.rules import policy as pol


def soh_at(record: dict, index: int) -> float | None:
    kind = record["trajectoryKind"]
    for p in record["points"]:
        key = p.get("cycle") if kind == "per-cycle" else p.get("checkpointIndex")
        if key == index:
            return p["soh"]
    return None


def evaluate(record: dict, claim: dict, policy: dict | None = None) -> dict:
    used = policy or pol.load_policy()
    tol = used["fade"]
    base = {
        "ruleId": "V3.2-fade",
        "policyId": used["policyId"],
        "definitionId": "DEC-V3-002",
        "amendmentId": "DEC-V3-007" if record["trajectoryKind"] == "checkpoint" else None,
        "sohDefinition": record["sohDefinition"],
        "referenceCycle": record["referenceCycle"],
    }

    if claim.get("claimClass", "trajectory") != "trajectory" and record["evidenceTier"] == "B":
        return {**base, "status": "insufficient_evidence", "reason": "TIER_B_ABSOLUTE"}

    claimed = claim.get("claimedFadePct")
    if claimed is None:
        return {**base, "status": "insufficient_evidence", "reason": "MISSING_CLAIM_VALUE"}

    start, end = claim["window"]["fromCycle"], claim["window"]["toCycle"]
    s0, s1 = soh_at(record, start), soh_at(record, end)
    if s0 is None or s1 is None:
        missing = [c for c, s in ((start, s0), (end, s1)) if s is None]
        return {**base, "status": "insufficient_evidence", "reason": "MISSING_POINT", "missing": missing}

    measured = (s0 - s1) / s0 * 100.0
    delta = measured - float(claimed)
    abs_tol = tol["absoluteTolerancePctPoints"]
    # bug-fix: OR must not grow without bound; cap relative band at 5x absolute
    tolerance = min(max(abs_tol, tol["relativeTolerance"] * abs(float(claimed))), 5 * abs_tol)
    status = "consistent" if abs(delta) <= tolerance else "inconsistent"

    return {
        **base,
        "status": status,
        "measuredFadePct": round(measured, 4),
        "claimedFadePct": float(claimed),
        "deltaPct": round(delta, 4),
        "tolerance": {"absPctPoints": abs_tol, "cappedPctPoints": round(tolerance, 4)},
    }
