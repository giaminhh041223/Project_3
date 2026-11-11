"""V5.2/rev2 — EOL (cycle-life) rule.

D1/D2 differ in the EOL *cycle*, not in the relative fade: D1 uses Q/1.1 Ah,
D2 uses Q/Q_ref.  This rule exists because the rev1 benchmark only asked fade
percentage questions, where the two definitions cancel out (ablation 0/24).
"""

from __future__ import annotations

from v3.rules import policy as pol

EOL_SOH = 0.80


def observed_eol(record: dict, definition: str = "D2") -> int | None:
    for p in record["points"]:
        soh = p["capacityAh"] / 1.1 if definition == "D1" else p["soh"]
        if soh < EOL_SOH:
            return p.get("cycle", p.get("checkpointIndex"))
    return None


def evaluate(record: dict, claim: dict, policy: dict | None = None) -> dict:
    used = policy or pol.load_policy()
    defn = claim.get("definitionUsed", record["sohDefinition"])
    base = {"ruleId": "V3.2b-eol", "policyId": used["policyId"], "definitionId": "DEC-V3-002"}
    claimed = claim.get("claimedEolCycle")
    if claimed is None:
        return {**base, "status": "insufficient_evidence", "reason": "MISSING_CLAIM_VALUE"}
    observed = observed_eol(record, defn)
    if observed is None:
        return {**base, "status": "insufficient_evidence", "reason": "EOL_NOT_REACHED"}
    delta = observed - int(claimed)
    tol = max(5, abs(int(claimed)) * used["fade"]["relativeTolerance"])
    return {**base, "status": "consistent" if abs(delta) <= tol else "inconsistent",
            "observedEolCycle": observed, "claimedEolCycle": int(claimed),
            "deltaCycles": delta, "toleranceCycles": round(tol, 1), "definitionUsed": defn}
