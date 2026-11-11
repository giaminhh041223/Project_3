"""V3.1 — comparability rule: can two trajectories be compared at all?

Missing/unknown axis never means "assume equal": the result is `not_comparable`
with a machine-readable reason, because a silent assumption would manufacture
comparability that the data does not support (D3-6).
"""

from __future__ import annotations

from v3.model.stage import classify_stage
from v3.rules import policy as pol


def stage_set(record: dict) -> set[str]:
    return {classify_stage(p["soh"]) for p in record["points"]}


def compare(rec_a: dict, rec_b: dict, policy: dict | None = None) -> dict:
    used = policy or pol.load_policy()
    p = used["comparability"]
    reasons: list[str] = []
    axes: dict[str, str] = {}

    ok, code = pol.rate_comparable(rec_a["measurementRate"], rec_b["measurementRate"],
                                   p["rateRelativeTolerance"])
    axes["rate"] = code
    if not ok:
        reasons.append(code)

    ok, code = pol.temperature_comparable(rec_a["temperatureBasis"], rec_b["temperatureBasis"],
                                          p["temperatureToleranceC"])
    axes["temperature"] = code
    if not ok:
        reasons.append(code)

    ma, mb = rec_a["referenceCycle"]["method"], rec_b["referenceCycle"]["method"]
    if p["requireSameReferenceMethod"] and ma != mb:
        axes["referenceMethod"] = "METHOD_MISMATCH"
        reasons.append("METHOD_MISMATCH")
    else:
        axes["referenceMethod"] = "METHOD_EQUAL"

    if rec_a.get("sohDefinition") != rec_b.get("sohDefinition"):
        axes["sohDefinition"] = "SOH_DEFINITION_MISMATCH"
        reasons.append("SOH_DEFINITION_MISMATCH")
    else:
        axes["sohDefinition"] = "SOH_DEFINITION_EQUAL"

    if rec_a.get("socWindowAchieved") != rec_b.get("socWindowAchieved"):
        axes["socWindow"] = "SOC_WINDOW_MISMATCH"
        reasons.append("SOC_WINDOW_MISMATCH")
    else:
        axes["socWindow"] = "SOC_WINDOW_EQUAL"

    pa, pb = rec_a.get("protocol"), rec_b.get("protocol")
    if pa and pb and pa != pb:
        axes["protocol"] = "PROTOCOL_MISMATCH"
        reasons.append("PROTOCOL_MISMATCH")
    elif pa and pb:
        axes["protocol"] = "PROTOCOL_EQUAL"
    else:
        axes["protocol"] = "PROTOCOL_UNDECLARED"

    overlap = stage_set(rec_a) & stage_set(rec_b)
    if p["requireStageOverlap"] and not overlap:
        axes["stage"] = "NO_STAGE_OVERLAP"
        reasons.append("NO_STAGE_OVERLAP")
    else:
        axes["stage"] = "STAGE_OVERLAP:" + ",".join(sorted(overlap)) if overlap else "STAGE_DECLARED"

    if rec_a["evidenceTier"] != rec_b["evidenceTier"]:
        axes["tier"] = "TIER_MISMATCH"
        if not p["tierMismatchComparable"]:
            reasons.append("TIER_MISMATCH")
    else:
        axes["tier"] = "TIER_EQUAL"

    kinds = (rec_a["trajectoryKind"], rec_b["trajectoryKind"])
    return {
        "ruleId": "V3.1-comparability",
        "status": "comparable" if not reasons else "not_comparable",
        "axes": axes,
        "reasons": reasons,
        "policyId": used["policyId"],
        "definitionId": "DEC-V3-002",
        "amendmentId": "DEC-V3-007" if "checkpoint" in kinds else None,
    }
