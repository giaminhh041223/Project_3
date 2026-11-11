"""V3.4 — abstention / coverage: machine-readable reasons and a coverage summary.

Abstention is a result, not an error: the engine must say *why* it refused
(missing reference, missing point, unknown rate, tier-too-low, upstream
not-comparable) so the ledger can be audited without reading prose.
"""

from __future__ import annotations

REASONS = {
    "MISSING_REFERENCE": "trajectory has no valid reference cycle",
    "MISSING_POINT": "claim window endpoint is not measured",
    "MISSING_CLAIM_VALUE": "claim does not state the value being checked",
    "RATE_UNKNOWN": "C-rate string cannot be parsed",
    "TEMP_UNKNOWN": "temperature string cannot be parsed",
    "RATE_MISMATCH": "C-rate differs beyond policy tolerance",
    "TEMP_MISMATCH": "temperature differs beyond policy tolerance",
    "METHOD_MISMATCH": "reference-cycle method differs (per-cycle vs checkpoint)",
    "NO_STAGE_OVERLAP": "the two trajectories share no SoH stage",
    "TIER_B_ABSOLUTE": "Tier B evidence cannot support an absolute-capacity claim",
    "CELL_MISMATCH": "results refer to different cells",
    "UPSTREAM_ABSTAIN": "an upstream result already abstained",
}


def abstain(reason: str, detail: str | None = None) -> dict:
    if reason not in REASONS:
        raise ValueError(f"unknown abstention reason: {reason}")
    return {"status": "insufficient_evidence", "reason": reason,
            "reasonText": REASONS[reason], "detail": detail}


def coverage(results: list[dict]) -> dict:
    total = len(results)
    by_status: dict[str, int] = {}
    by_reason: dict[str, int] = {}
    for r in results:
        by_status[r["status"]] = by_status.get(r["status"], 0) + 1
        if r.get("reason"):
            by_reason[r["reason"]] = by_reason.get(r["reason"], 0) + 1
    return {
        "total": total,
        "byStatus": by_status,
        "abstainReasons": by_reason,
        "coverageRate": round(1 - (by_status.get("insufficient_evidence", 0) + by_status.get("not_comparable", 0)) / total, 4) if total else 0.0,
    }
