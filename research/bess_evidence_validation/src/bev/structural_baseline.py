"""Fair structural six-check baseline (B0P) for claim-level comparison."""
from __future__ import annotations

from .model import Bundle
from .rules import INC, INS, PASS, make_assessment


def run_structural_six(bundle: Bundle) -> list[dict]:
    results: list[dict] = []
    for claim in bundle.claims.values():
        checks: list[dict] = []
        missing: list[str] = []
        invalid: list[str] = []

        def check(check_id: str, ok: bool, detail: str, failure_kind: str = "missing") -> None:
            checks.append(
                {
                    "axis": check_id,
                    "operator": "structural",
                    "expected": "present/valid",
                    "actual": detail,
                    "result": "pass" if ok else "fail",
                }
            )
            if not ok:
                (invalid if failure_kind == "invalid" else missing).append(detail)

        check("S01-fields", all([claim.claim_id, claim.subject, claim.quantity_kind, claim.raw_unit_text]), "required identity fields")
        check(
            "S02-numeric",
            isinstance(claim.raw_value, (int, float)) and not isinstance(claim.raw_value, bool),
            "rawValue numeric",
            "invalid",
        )
        check("S03-unit-text", bool(claim.raw_unit_text), "rawUnitText")
        check("S04-subject", claim.subject in bundle.assets, f"subject:{claim.subject}", "invalid")
        check("S05-context", claim.context_id in bundle.contexts, f"context:{claim.context_id}", "invalid")
        check("S06-evidence", bool(claim.source_evidence), "sourceEvidence")

        if invalid:
            status = INC
            explanation = "B0P six-check structural baseline phát hiện field/asset không hợp lệ."
        elif missing:
            status = INS
            explanation = "B0P six-check structural baseline phát hiện field/asset còn thiếu."
        else:
            status = PASS
            explanation = "B0P six-check structural baseline pass."
        results.append(
            make_assessment(
                bundle.bundle_id,
                "B0P",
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
