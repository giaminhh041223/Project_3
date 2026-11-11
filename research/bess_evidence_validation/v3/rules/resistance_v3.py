METHODS = {"pulse", "dcir", "eis"}


def evaluate(claim: dict, evidence: dict) -> dict:
    method = str(claim.get("method", "")).lower()
    if method not in METHODS:
        return {"status": "insufficient_evidence", "reason": "MISSING_METHOD"}
    if evidence.get("evidenceTier") not in {"A", "B"}:
        return {"status": "insufficient_evidence", "reason": "MISSING_TIER"}
    return {"status": "consistent", "method": method, "tier": evidence["evidenceTier"]}
