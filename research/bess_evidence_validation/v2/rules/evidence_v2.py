"""W3.6 evidence adequacy (provisional).

Deterministic profile check; never returns inconsistent. Calibration validity
window is deferred to W4/W5.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

PASS = "consistent_with_checked_rules"
INS = "insufficient_evidence"
PROFILES = {"none": 0, "documented": 1, "reported-test": 2, "qualified-test": 3, "derivation": 3}


@dataclass(frozen=True)
class EvidenceRecord:
    evidence_id: str
    type: str
    publisher: str | None = None
    document: str | None = None
    source_locator: str | None = None
    test_id: str | None = None
    subject: str | None = None
    method: str | None = None
    source: str | None = None
    calibration: str | None = None
    equipment: str | None = None
    sample: str | None = None
    formula: str | None = None
    inputs: tuple[str, ...] = field(default_factory=tuple)
    units: tuple[str, ...] = field(default_factory=tuple)
    applies_to_subject: str | None = None


@dataclass(frozen=True)
class ClaimRef:
    claim_id: str
    subject: str | None
    assertion_type: str
    claim_use: str = "descriptive"


def _missing_fields(evidence: EvidenceRecord, claim: ClaimRef) -> list[str]:
    eid = evidence.evidence_id
    missing: list[str] = []
    if evidence.type == "SourceDocument":
        for name, value in (("publisher", evidence.publisher), ("document", evidence.document), ("sourceLocator", evidence.source_locator)):
            if not value:
                missing.append(f"evidence.{eid}.{name}")
    elif evidence.type == "MeasurementRecord":
        for name, value in (("testId", evidence.test_id), ("subject", evidence.subject), ("method", evidence.method), ("source", evidence.source or evidence.publisher), ("sourceLocator", evidence.source_locator)):
            if not value:
                missing.append(f"evidence.{eid}.{name}")
    elif evidence.type == "QualifiedMeasurement":
        for name, value in (("testId", evidence.test_id), ("subject", evidence.subject), ("method", evidence.method), ("source", evidence.source or evidence.publisher), ("sourceLocator", evidence.source_locator), ("equipment", evidence.equipment), ("calibration", evidence.calibration), ("sample", evidence.sample)):
            if not value:
                missing.append(f"evidence.{eid}.{name}")
    elif evidence.type == "DerivationRecord":
        for name, value in (("formula", evidence.formula), ("inputs", evidence.inputs), ("units", evidence.units)):
            if not value:
                missing.append(f"evidence.{eid}.{name}")
    else:
        missing.append(f"evidence.{eid}.type")
    if evidence.applies_to_subject and claim.subject and evidence.applies_to_subject != claim.subject:
        missing.append(f"evidence.{eid}.scope_mismatch")
    if evidence.subject and claim.subject and evidence.subject != claim.subject:
        missing.append(f"evidence.{eid}.subject_mismatch")
    return missing


def _profile(records: Iterable[EvidenceRecord]) -> str:
    profiles = {r.type for r in records}
    if "QualifiedMeasurement" in profiles:
        return "qualified-test"
    if "MeasurementRecord" in profiles:
        return "reported-test"
    if "SourceDocument" in profiles:
        return "documented"
    if "DerivationRecord" in profiles:
        return "derivation"
    return "none"


def _required(claim: ClaimRef) -> str:
    if claim.claim_use == "quality-qualified":
        return "qualified-test"
    if claim.assertion_type == "measured":
        return "reported-test"
    if claim.assertion_type == "derived":
        return "derivation"
    if claim.assertion_type == "published":
        return "documented"
    return "none"


def assess_evidence(claim: ClaimRef, records: Iterable[EvidenceRecord]) -> dict:
    records = list(records)
    missing: list[str] = []
    for record in records:
        missing.extend(_missing_fields(record, claim))
    profile = _profile(records)
    required = _required(claim)
    adequate = bool(records) and not missing and PROFILES[profile] >= PROFILES[required]
    return {
        "claimId": claim.claim_id,
        "profile": profile,
        "required": required,
        "status": PASS if adequate else INS,
        "missing": missing,
        "evidenceIds": [r.evidence_id for r in records],
        "neverInconsistent": True,
    }
