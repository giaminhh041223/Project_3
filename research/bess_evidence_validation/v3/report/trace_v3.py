"""V3.5 — trace builder: rule/policy/evidence/definition/missing in one record.

Every assessment must be reproducible from its trace: which rule version, which
policy and tolerances, which definitions (DEC-V3-002, DEC-V3-007 for checkpoint),
which evidence locator/hash, and which fields were missing.
"""

from __future__ import annotations

import hashlib
from datetime import date

from v3.rules import policy as pol

RULE_VERSION = "3.0.0"


def build(result: dict, record: dict | None = None, claim: dict | None = None) -> dict:
    record = record or {}
    claim = claim or {}
    evidence = record.get("evidence", {})
    trace = {
        "traceVersion": "1.0",
        "generated": date.today().isoformat(),
        "ruleId": result.get("ruleId"),
        "ruleVersion": RULE_VERSION,
        "policyId": result.get("policyId"),
        "policyVersion": pol.load_policy()["version"],
        "definitions": {
            "definitionId": result.get("definitionId", "DEC-V3-002"),
            "amendmentId": result.get("amendmentId"),
            "sohDefinition": result.get("sohDefinition") or record.get("sohDefinition"),
        },
        "evidence": {
            "sourceId": record.get("sourceId"),
            "locator": evidence.get("locator"),
            "sha256": evidence.get("sha256"),
            "tier": record.get("evidenceTier"),
        },
        "inputs": {
            "trajectoryId": record.get("trajectoryId"),
            "claimId": claim.get("claimId"),
            "window": claim.get("window"),
            "referenceCycle": result.get("referenceCycle") or record.get("referenceCycle"),
        },
        "result": {k: v for k, v in result.items()
                   if k in {"status", "reason", "measuredFadePct", "claimedFadePct",
                            "deltaPct", "conflict", "deltaPctPoints", "axes", "reasons"}},
        "missing": result.get("missing", []),
    }
    payload = f"{trace['ruleId']}|{trace['inputs']['trajectoryId']}|{trace['inputs']['claimId']}|{trace['result']}"
    trace["traceId"] = "TR3-" + hashlib.sha1(payload.encode()).hexdigest()[:10]
    return trace

