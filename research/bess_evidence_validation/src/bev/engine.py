"""Engine orchestration and deterministic assessment hashes."""
from __future__ import annotations

from hashlib import sha256
import json
from itertools import combinations

from .model import Bundle
from .rules import INC, INS, NC, PASS, run_r01, run_r02, run_r03, run_r04, run_r05, run_r06

PROFILES = {
    "B0": {"rules": ["R01"], "r01_strict": False},
    "B0P": {"rules": ["R01"], "r01_strict": True},
    "B1": {"rules": ["R01", "R02", "R03"], "r01_strict": True},
    "B2": {"rules": ["R01", "R02", "R03", "R05"], "r01_strict": True},
    "B3": {"rules": ["R01", "R02", "R03", "R04", "R05", "R06"], "r01_strict": True},
    "B3_NO_R04": {"rules": ["R01", "R02", "R03", "R05", "R06"], "r01_strict": True},
    "B3_NO_R05": {"rules": ["R01", "R02", "R03", "R04"], "r01_strict": True},
    "B3_NO_R06": {"rules": ["R01", "R02", "R03", "R04", "R05"], "r01_strict": True},
}


def _hash(assessment: dict) -> str:
    payload = {k: v for k, v in assessment.items() if k not in ("assessmentHash", "explanation")}
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return "sha256:" + sha256(raw.encode("utf-8")).hexdigest()


def _sort_key(assessment: dict) -> tuple:
    order = {"R01": 1, "R02": 2, "R03": 3, "R04": 4, "R05": 5, "R06": 6}
    focus = assessment.get("focus", {})
    return (
        order.get(assessment["ruleId"], 99),
        focus.get("claimId", ""),
        focus.get("leftClaim", ""),
        focus.get("rightClaim", ""),
    )


def run_bundle(bundle: Bundle, profile: str = "B3") -> dict:
    if profile not in PROFILES:
        raise ValueError(f"Unknown profile: {profile}")
    selected = PROFILES[profile]
    rules = set(selected["rules"])
    assessments: list[dict] = []

    if "R01" in rules:
        assessments.extend(run_r01(bundle, strict=selected["r01_strict"]))
    if "R02" in rules:
        assessments.extend(run_r02(bundle))
    if "R03" in rules:
        assessments.extend(run_r03(bundle))
    if "R04" in rules:
        assessments.extend(run_r04(bundle))

    comparable = {}
    if "R05" in rules:
        r05, comparable = run_r05(bundle)
        assessments.extend(r05)
    if "R06" in rules:
        assessments.extend(run_r06(bundle, comparable))

    for assessment in assessments:
        assessment["assessmentHash"] = _hash(assessment)
    assessments.sort(key=_sort_key)

    counts = {PASS: 0, INC: 0, INS: 0, NC: 0}
    for assessment in assessments:
        counts[assessment["status"]] = counts.get(assessment["status"], 0) + 1

    pair_count = sum(len(list(combinations(group.claim_ids, 2))) for group in bundle.comparison_groups)
    coverage = {}
    for rule in ("R01", "R02", "R03", "R04", "R05", "R06"):
        if rule not in rules:
            coverage[rule] = {"selected": False, "evaluated": 0, "notApplicable": 0, "notSelected": 1}
        else:
            evaluated = sum(1 for a in assessments if a["ruleId"] == rule)
            not_applicable = 0
            if rule == "R05":
                not_applicable = 0 if pair_count else 1
            elif rule == "R06":
                not_applicable = max(pair_count - evaluated, 0)
            coverage[rule] = {
                "selected": True,
                "evaluated": evaluated,
                "notApplicable": not_applicable,
                "notSelected": 0,
            }

    flags = {
        "hasInconsistent": counts[INC] > 0,
        "hasInsufficient": counts[INS] > 0,
        "hasNotComparable": counts[NC] > 0,
        "coverageComplete": all(item["selected"] for item in coverage.values()),
    }
    return {
        "bundleId": bundle.bundle_id,
        "profile": profile,
        "assessments": assessments,
        "counts": counts,
        "flags": flags,
        "coverage": coverage,
    }
