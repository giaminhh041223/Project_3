"""Deterministic MVP rules R01-R06.

All rules return assessment dictionaries; they never read labels or network.
"""
from __future__ import annotations

from itertools import combinations
from typing import Any

from .model import Bundle, Claim
from .units import canonical_value, quantity_key, raw_unit_key, resolve_unit, unit_compatible

PASS = "consistent_with_checked_rules"
INC = "inconsistent"
INS = "insufficient_evidence"
NC = "not_comparable"

RULE_VERSION = "1.1.1"
CLAIM_LEVELS = {"cell", "module", "pack", "stack", "system", "sample"}
LEVEL_RANK = {"cell": 0, "module": 1, "pack": 2, "stack": 3, "system": 4}
DEFINITIONS = {"nominal", "rated", "usable", "limit", "test-reference"}
ASSERTIONS = {"published", "measured", "derived"}
USES = {"descriptive", "comparison", "quality-qualified"}


def _status_severity(status: str) -> str:
    if status == INC:
        return "error"
    if status in (INS, NC):
        return "warning"
    return "info"


def make_assessment(
    bundle_id: str,
    rule_id: str,
    record_type: str,
    coverage: str,
    status: str,
    *,
    focus: dict,
    checks: list[dict] | None = None,
    evidence: list[str] | None = None,
    missing: list[str] | None = None,
    policy_id: str | None = None,
    explanation: str = "",
    outcome: str | None = None,
    comparability: str | None = None,
) -> dict:
    if focus.get("claimId"):
        focus_key = focus["claimId"]
    else:
        group_id = focus.get("comparisonGroupId", "")
        focus_key = f"{group_id}:{focus.get('leftClaim')}|{focus.get('rightClaim')}"
    assessment = {
        "assessmentId": f"{bundle_id}:{rule_id}:{focus_key}",
        "bundleId": bundle_id,
        "recordType": record_type,
        "ruleId": rule_id,
        "ruleVersion": RULE_VERSION,
        "coverage": coverage,
        "outcome": outcome,
        "comparability": comparability,
        "status": status,
        "severity": _status_severity(status),
        "focus": focus,
        "checks": checks or [],
        "policyId": policy_id,
        "evidence": evidence or [],
        "missing": missing or [],
        "ruleSource": "protocol/rule_register.csv",
        "policySource": "protocol/evidence_matrix.md",
        "explanation": explanation,
    }
    return assessment


def run_r01(bundle: Bundle, strict: bool = True) -> list[dict]:
    results: list[dict] = []
    for claim in bundle.claims.values():
        checks: list[dict] = []
        missing: list[str] = []
        invalid: list[str] = []

        required = ["claimId", "subject", "quantityKind", "rawValue", "rawUnitText"]
        if strict:
            required += ["quantityDefinition", "assertionType", "claimUse", "contextId", "sourceEvidence"]
        for field in required:
            value = getattr(claim, _snake(field), None)
            if value is None or value == "" or (field == "sourceEvidence" and not claim.source_evidence_declared):
                missing.append(field)
        if claim.claim_id in bundle.duplicate_claim_ids:
            invalid.append("claimId:duplicate")

        if claim.raw_value is not None and (
            not isinstance(claim.raw_value, (int, float)) or isinstance(claim.raw_value, bool)
        ):
            invalid.append("rawValue:not_numeric")
        if strict and claim.quantity_definition not in DEFINITIONS:
            invalid.append("quantityDefinition:invalid")
        if strict and claim.assertion_type not in ASSERTIONS:
            invalid.append("assertionType:invalid")
        if strict and claim.claim_use not in USES:
            invalid.append("claimUse:invalid")
        if strict and claim.source_evidence is not None and not isinstance(claim.source_evidence, list):
            invalid.append("sourceEvidence:not_list")

        if invalid:
            status = INC
            explanation = "Claim có trường bắt buộc nhưng sai kiểu/giá trị enum."
        elif missing:
            status = INS
            explanation = "Claim thiếu trường bắt buộc để đánh giá cấu trúc."
        else:
            status = PASS
            explanation = "Claim có đủ trường cấu trúc bắt buộc."

        checks.append(
            {
                "axis": "required_fields",
                "operator": "present",
                "expected": required,
                "actual": "ok" if not missing and not invalid else "missing/invalid",
                "result": "pass" if status == PASS else "fail",
            }
        )
        results.append(
            make_assessment(
                bundle.bundle_id,
                "R01",
                "claim_assessment",
                "evaluated",
                status,
                focus={"claimId": claim.claim_id},
                checks=checks,
                evidence=claim.source_evidence,
                missing=missing + invalid,
                explanation=explanation,
                outcome="pass" if status == PASS else ("fail" if status == INC else "unknown"),
            )
        )
    return results


def _snake(name: str) -> str:
    mapping = {
        "claimId": "claim_id",
        "subject": "subject",
        "quantityKind": "quantity_kind",
        "rawValue": "raw_value",
        "rawUnitText": "raw_unit_text",
        "quantityDefinition": "quantity_definition",
        "assertionType": "assertion_type",
        "claimUse": "claim_use",
        "contextId": "context_id",
        "sourceEvidence": "source_evidence",
    }
    return mapping[name]


def run_r02(bundle: Bundle) -> list[dict]:
    results: list[dict] = []
    for claim in bundle.claims.values():
        checks: list[dict] = []
        missing: list[str] = []
        invalid: list[str] = []
        qkey = quantity_key(claim)
        compatible, _, unit = unit_compatible(claim)
        unit_resolved, unit_recognized = resolve_unit(claim)
        raw_key = raw_unit_key(claim.raw_unit_text)
        invalid_definition = claim.quantity_definition not in DEFINITIONS

        if qkey is None:
            missing.append("quantityKind")
        if not unit_recognized:
            missing.append("unit:unrecognized")
        if claim.unit_iri and raw_key and unit_resolved and raw_key != unit_resolved:
            invalid.append("unitIri/rawUnitText:mismatch")

        if invalid_definition or invalid or (qkey is not None and unit is not None and not compatible):
            status = INC
            explanation = "Đơn vị không tương thích quantity kind, định nghĩa không hợp lệ hoặc IRI/raw unit xung đột."
        elif missing or qkey is None or qkey not in _known_quantity_keys():
            status = INS
            explanation = "Không xác định được quantity kind/đơn vị để kiểm tra dimension."
        else:
            status = PASS
            explanation = "Quantity kind và đơn vị tương thích allowlist."

        checks.append(
            {
                "axis": "quantity/unit",
                "operator": "dimension-compatible",
                "expected": f"{qkey}:{unit}",
                "actual": f"{claim.quantity_kind}:{claim.raw_unit_text or claim.unit_iri}",
                "result": "pass" if status == PASS else "fail",
            }
        )
        results.append(
            make_assessment(
                bundle.bundle_id,
                "R02",
                "claim_assessment",
                "evaluated",
                status,
                focus={"claimId": claim.claim_id},
                checks=checks,
                evidence=claim.source_evidence,
                missing=missing,
                explanation=explanation,
                outcome="pass" if status == PASS else ("fail" if status == INC else "unknown"),
            )
        )
    return results


def _known_quantity_keys() -> set[str]:
    from .units import QUANTITY_UNITS

    return set(QUANTITY_UNITS)


def run_r03(bundle: Bundle) -> list[dict]:
    results: list[dict] = []
    for claim in bundle.claims.values():
        checks: list[dict] = []
        missing: list[str] = []
        invalid: list[str] = []
        asset = bundle.assets.get(claim.subject) if claim.subject else None

        if asset is None:
            invalid.append("subject:not_found")
        else:
            if asset.level is None:
                missing.append("asset.level")
            elif asset.level not in CLAIM_LEVELS:
                invalid.append("asset.level:invalid")
            if asset.part_of:
                parent = bundle.assets.get(asset.part_of)
                if parent is None:
                    invalid.append("partOf:not_found")
                elif parent.asset_id == asset.asset_id:
                    invalid.append("partOf:self")
                elif parent.level is None:
                    missing.append("parent.level")
                elif parent.level not in CLAIM_LEVELS:
                    invalid.append("parent.level:invalid")
                elif asset.level in LEVEL_RANK and parent.level in LEVEL_RANK:
                    if LEVEL_RANK[parent.level] <= LEVEL_RANK[asset.level]:
                        invalid.append("partOf:hierarchy")
                elif asset.level in LEVEL_RANK:
                    invalid.append("parent.level:hierarchy")
                # sample can be part of another asset without a rank constraint.
            if _has_cycle(bundle, asset.asset_id):
                invalid.append("partOf:cycle")

        if invalid:
            status = INC
            explanation = "Subject/asset level hoặc quan hệ part-of không hợp lệ."
        elif missing:
            status = INS
            explanation = "Không xác định được cấp đối tượng của subject."
        else:
            status = PASS
            explanation = "Subject và quan hệ part-of hợp lệ."

        checks.append(
            {
                "axis": "entity",
                "operator": "level/part-of",
                "expected": "asset với level hợp lệ",
                "actual": f"{claim.subject}:{asset.level if asset else 'missing'}",
                "result": "pass" if status == PASS else "fail",
            }
        )
        results.append(
            make_assessment(
                bundle.bundle_id,
                "R03",
                "claim_assessment",
                "evaluated",
                status,
                focus={"claimId": claim.claim_id},
                checks=checks,
                evidence=claim.source_evidence,
                missing=missing + invalid,
                explanation=explanation,
                outcome="pass" if status == PASS else ("fail" if status == INC else "unknown"),
            )
        )
    return results


def _has_cycle(bundle: Bundle, start: str) -> bool:
    seen: set[str] = set()
    current = bundle.assets.get(start)
    while current and current.part_of:
        if current.asset_id in seen:
            return True
        seen.add(current.asset_id)
        current = bundle.assets.get(current.part_of)
    return False


def _evidence_ok(evidence, claim: Claim) -> tuple[bool, str, list[str]]:
    missing: list[str] = []
    etype = evidence.type
    if etype == "SourceDocument":
        for field, value in (
            ("publisher", evidence.publisher),
            ("document", evidence.document),
            ("sourceLocator", evidence.source_locator),
        ):
            if not value:
                missing.append(f"evidence.{evidence.evidence_id}.{field}")
    elif etype == "MeasurementRecord":
        for field, value in (
            ("testId", evidence.test_id),
            ("subject", evidence.subject),
            ("method", evidence.method),
            ("source", evidence.source or evidence.publisher),
            ("sourceLocator", evidence.source_locator),
        ):
            if not value:
                missing.append(f"evidence.{evidence.evidence_id}.{field}")
    elif etype == "QualifiedMeasurement":
        for field, value in (
            ("testId", evidence.test_id),
            ("subject", evidence.subject),
            ("method", evidence.method),
            ("source", evidence.source or evidence.publisher),
            ("sourceLocator", evidence.source_locator),
            ("equipment", evidence.equipment),
            ("calibration", evidence.calibration),
            ("sample", evidence.sample),
        ):
            if not value:
                missing.append(f"evidence.{evidence.evidence_id}.{field}")
    elif etype == "DerivationRecord":
        for field, value in (
            ("formula", evidence.formula),
            ("inputs", evidence.inputs),
            ("units", evidence.units),
        ):
            if not value:
                missing.append(f"evidence.{evidence.evidence_id}.{field}")
    else:
        missing.append(f"evidence.{evidence.evidence_id}.type")

    if evidence.applies_to_subject and claim.subject and evidence.applies_to_subject != claim.subject:
        missing.append(f"evidence.{evidence.evidence_id}.scope_mismatch")
    if evidence.subject and claim.subject and evidence.subject != claim.subject:
        missing.append(f"evidence.{evidence.evidence_id}.subject_mismatch")
    return not missing, etype, missing


def run_r04(bundle: Bundle) -> list[dict]:
    results: list[dict] = []
    comparison_claims = {
        claim_id
        for group in bundle.comparison_groups
        for claim_id in group.claim_ids
    }
    use_rank = {"descriptive": 0, "comparison": 1, "quality-qualified": 2}
    for claim in bundle.claims.values():
        evidence_ids = [eid for eid in claim.source_evidence if eid]
        resolved = [bundle.evidence.get(eid) for eid in evidence_ids]
        missing_refs = [eid for eid in evidence_ids if eid not in bundle.evidence]
        missing: list[str] = [f"evidence:{eid}:not_found" for eid in missing_refs]
        checks: list[dict] = []
        has_documented = False
        has_reported = False
        has_qualified = False
        has_derivation = False
        if not evidence_ids:
            missing.append("sourceEvidence:empty")
        for eid, ev in zip(evidence_ids, resolved):
            if ev is None:
                continue
            ok, etype, ev_missing = _evidence_ok(ev, claim)
            missing.extend(ev_missing)
            if ok and etype == "QualifiedMeasurement":
                has_qualified = True
            elif ok and etype == "MeasurementRecord":
                has_reported = True
            elif ok and etype == "SourceDocument":
                has_documented = True
            elif ok and etype == "DerivationRecord":
                has_derivation = True

        if has_qualified:
            profile = "qualified-test"
        elif has_reported:
            profile = "reported-test"
        elif has_documented:
            profile = "documented"
        elif has_derivation:
            profile = "derivation"
        else:
            profile = "none"

        declared = claim.claim_use or "descriptive"
        effective_use = declared
        if claim.claim_id in comparison_claims and use_rank.get(declared, 0) < use_rank["comparison"]:
            effective_use = "comparison"

        if effective_use == "quality-qualified":
            adequate = has_qualified
            required = "qualified-test"
        elif claim.assertion_type == "measured":
            adequate = has_reported or has_qualified
            required = "reported-test"
        elif claim.assertion_type == "derived":
            adequate = has_derivation
            required = "derivation"
        elif claim.assertion_type == "published":
            adequate = has_documented
            required = "documented"
        else:
            adequate = False
            required = "unknown"

        adequate = adequate and not missing
        status = PASS if adequate else INS
        if status == PASS:
            explanation = (
                f"Evidence profile {profile} đáp ứng yêu cầu {required}; "
                f"effectiveUse={effective_use}."
            )
        else:
            explanation = (
                f"Evidence profile {profile} không đáp ứng yêu cầu {required} "
                f"hoặc thiếu trường bắt buộc; effectiveUse={effective_use}."
            )
        checks.append(
            {
                "axis": "evidence",
                "operator": "profile>=required",
                "expected": required,
                "actual": profile,
                "effectiveUse": effective_use,
                "result": "pass" if adequate else "fail",
            }
        )
        results.append(
            make_assessment(
                bundle.bundle_id,
                "R04",
                "claim_assessment",
                "evaluated",
                status,
                focus={"claimId": claim.claim_id},
                checks=checks,
                evidence=evidence_ids,
                missing=missing,
                explanation=explanation,
                outcome="pass" if status == PASS else "unknown",
            )
        )
    return results


def _context_compare(bundle: Bundle, left: Claim, right: Claim, group) -> tuple[str, list[dict], list[str], str | None]:
    """Return status, checks, missing, policy_id."""
    checks: list[dict] = []
    missing: list[str] = []
    ctx_a = bundle.contexts.get(left.context_id or "")
    ctx_b = bundle.contexts.get(right.context_id or "")
    policy = bundle.policies.get(group.policy_id)
    if ctx_a is None or ctx_b is None:
        return INS, checks, ["context:not_found"], group.policy_id
    if policy is None:
        return INS, checks, ["policy:not_found"], group.policy_id

    if (
        left.subject != right.subject
        or quantity_key(left) != quantity_key(right)
        or left.quantity_definition != right.quantity_definition
        or left.subject != group.subject
        or quantity_key(left) != quantity_key(group)
        or left.quantity_definition != group.quantity_definition
    ):
        checks.append(
            {
                "axis": "identity",
                "operator": "same-subject/quantity/definition",
                "expected": f"{group.subject}|{group.quantity_kind}|{group.quantity_definition}",
                "actual": f"{left.subject}|{left.quantity_kind}|{left.quantity_definition} vs {right.subject}|{right.quantity_kind}|{right.quantity_definition}",
                "result": "mismatch",
            }
        )
        return NC, checks, missing, group.policy_id

    for name, ctx in (("left", ctx_a), ("right", ctx_b)):
        if ctx.subject and ctx.subject != group.subject:
            checks.append(
                {
                    "axis": f"context.{name}.subject",
                    "operator": "same-subject",
                    "expected": group.subject,
                    "actual": ctx.subject,
                    "result": "mismatch",
                }
            )
        if ctx.policy_id and ctx.policy_id != group.policy_id:
            checks.append(
                {
                    "axis": f"context.{name}.policy",
                    "operator": "same-policy",
                    "expected": group.policy_id,
                    "actual": ctx.policy_id,
                    "result": "mismatch",
                }
            )
    if any(check["result"] == "mismatch" for check in checks):
        return NC, checks, missing, group.policy_id

    for axis in policy.required_axes:
        value_a = _axis(ctx_a, axis)
        value_b = _axis(ctx_b, axis)
        if value_a is None or value_b is None:
            missing.append(f"context.{axis}")
            checks.append(
                {
                    "axis": axis,
                    "operator": "present",
                    "expected": "both",
                    "actual": f"{value_a} vs {value_b}",
                    "result": "missing",
                }
            )
            continue
        if axis in ("temperatureC", "cRate", "relativeHumidity"):
            tolerance = float(policy.tolerances.get(axis, 0.0))
            same = abs(float(value_a) - float(value_b)) <= tolerance
        else:
            same = str(value_a) == str(value_b)
        checks.append(
            {
                "axis": axis,
                "operator": "within-tolerance" if axis in policy.tolerances else "exact",
                "expected": value_a,
                "actual": value_b,
                "result": "pass" if same else "mismatch",
            }
        )

    if any(check["result"] == "mismatch" for check in checks):
        return NC, checks, missing, group.policy_id
    if missing:
        return INS, checks, missing, group.policy_id
    return PASS, checks, missing, group.policy_id


def _axis(ctx, axis: str):
    mapping = {
        "temperatureC": ctx.temperature_c,
        "cRate": ctx.c_rate,
        "socWindow": ctx.soc_window,
        "method": ctx.method,
        "voltageWindow": ctx.voltage_window,
        "relativeHumidity": ctx.relative_humidity,
    }
    return mapping.get(axis)


def run_r05(bundle: Bundle) -> tuple[list[dict], dict[tuple[str, str, str], dict]]:
    results: list[dict] = []
    comparable: dict[tuple[str, str, str], dict] = {}
    for group in bundle.comparison_groups:
        claims = [bundle.claims.get(cid) for cid in group.claim_ids]
        if any(claim is None for claim in claims):
            # A group with missing claims cannot be compared.
            existing = [cid for cid in group.claim_ids if cid in bundle.claims]
            focus = {"leftClaim": existing[0] if existing else "", "rightClaim": "", "comparisonGroupId": group.group_id}
            results.append(
                make_assessment(
                    bundle.bundle_id,
                    "R05",
                    "comparability_assessment",
                    "evaluated",
                    INS,
                    focus=focus,
                    missing=["comparisonGroup:missing_claim"],
                    policy_id=group.policy_id,
                    comparability="unknown",
                    explanation="Comparison group tham chiếu claim không tồn tại.",
                )
            )
            continue
        for left, right in combinations(claims, 2):
            status, checks, missing, policy_id = _context_compare(bundle, left, right, group)
            comp = "comparable" if status == PASS else (NC if status == NC else "unknown")
            results.append(
                make_assessment(
                    bundle.bundle_id,
                    "R05",
                    "comparability_assessment",
                    "evaluated",
                    status,
                    focus={
                        "leftClaim": left.claim_id,
                        "rightClaim": right.claim_id,
                        "comparisonGroupId": group.group_id,
                    },
                    checks=checks,
                    evidence=list(dict.fromkeys(left.source_evidence + right.source_evidence)),
                    missing=missing,
                    policy_id=policy_id,
                    comparability=comp,
                    explanation=(
                        "Hai claim đủ điều kiện so sánh theo policy."
                        if status == PASS
                        else (
                            "Hai claim không đủ điều kiện so sánh do khác context/policy."
                            if status == NC
                            else "Thiếu context/policy để xác định comparability."
                        )
                    ),
                )
            )
            key = (group.group_id, left.claim_id, right.claim_id)
            comparable[key] = {"status": status, "group": group, "left": left, "right": right}
    return results, comparable


def run_r06(bundle: Bundle, comparable: dict[tuple[str, str, str], dict]) -> list[dict]:
    results: list[dict] = []
    for (_, _, _), item in comparable.items():
        if item["status"] != PASS:
            continue
        group = item["group"]
        left = item["left"]
        right = item["right"]
        checks: list[dict] = []
        value_a = canonical_value(left)
        value_b = canonical_value(right)
        if value_a is None or value_b is None:
            results.append(
                make_assessment(
                    bundle.bundle_id,
                    "R06",
                    "conflict_assessment",
                    "evaluated",
                    INS,
                    focus={
                        "leftClaim": left.claim_id,
                        "rightClaim": right.claim_id,
                        "comparisonGroupId": group.group_id,
                    },
                    checks=checks,
                    evidence=list(dict.fromkeys(left.source_evidence + right.source_evidence)),
                    missing=["value:not_numeric_or_not_convertible"],
                    policy_id=group.policy_id,
                    comparability="comparable",
                    outcome="unknown",
                    explanation="Không chuyển đổi an toàn giá trị để kiểm tra conflict.",
                )
            )
            continue
        policy = bundle.policies[group.policy_id]
        difference = abs(value_a - value_b)
        tolerance = policy.value_tolerance_relative * max(abs(value_a), abs(value_b), 1e-12)
        same = difference <= tolerance
        status = PASS if same else INC
        checks.append(
            {
                "axis": "value",
                "operator": "within-relative-tolerance",
                "expected": f"|Δ| <= {tolerance}",
                "actual": f"|Δ| = {difference}",
                "result": "pass" if same else "mismatch",
            }
        )
        results.append(
            make_assessment(
                bundle.bundle_id,
                "R06",
                "conflict_assessment",
                "evaluated",
                status,
                focus={
                    "leftClaim": left.claim_id,
                    "rightClaim": right.claim_id,
                    "comparisonGroupId": group.group_id,
                },
                checks=checks,
                evidence=list(dict.fromkeys(left.source_evidence + right.source_evidence)),
                policy_id=group.policy_id,
                comparability="comparable",
                outcome="pass" if same else "fail",
                explanation=(
                    "Hai giá trị nằm trong tolerance của policy."
                    if same
                    else "Hai giá trị vượt tolerance trong cùng context so sánh."
                ),
            )
        )
    return results
