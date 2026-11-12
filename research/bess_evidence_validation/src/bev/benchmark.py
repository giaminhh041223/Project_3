"""Benchmark harness with strict rule/focus/status matching."""
from __future__ import annotations

from pathlib import Path
import json

from .engine import PROFILES, run_bundle
from .model import Bundle
from .rules import INC, INS, NC, PASS

RULES = ("R01", "R02", "R03", "R04", "R05", "R06")


def _focus_key(focus: dict) -> str:
    if focus.get("claimId"):
        return "claim:" + focus["claimId"]
    left, right = sorted([focus.get("leftClaim", ""), focus.get("rightClaim", "")])
    return f"pair:{left}|{right}"


def _actual_map(result: dict) -> dict[tuple[str, str], str]:
    return {
        (assessment["ruleId"], _focus_key(assessment.get("focus", {}))): assessment["status"]
        for assessment in result["assessments"]
    }


def _expected_list(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


MVP_PREFIXES = ("B-", "T-")  # MVP fixture cases; A3 cases (R-, MD-, MT-) are scored by tools/run_e1.py


def _case_dirs(cases_root: Path, split: str, prefixes: tuple[str, ...] | None = None) -> list[Path]:
    split_root = cases_root / split
    if not split_root.exists():
        return []
    return sorted(
        path for path in split_root.iterdir() if path.is_dir() and (prefixes is None or path.name.startswith(prefixes))
    )


def evaluate_profile(cases_root: Path, split: str, profile: str, prefixes: tuple[str, ...] | None = None) -> dict:
    per_case = []
    totals = {rule: {"tp": 0, "fp": 0, "fn": 0} for rule in RULES}
    actual_counts = {PASS: 0, INC: 0, INS: 0, NC: 0}
    expected_counts = {PASS: 0, INC: 0, INS: 0, NC: 0}
    metric = {
        "expectedFindings": 0,
        "detectedFindings": 0,
        "missedFindings": 0,
        "incorrectInconsistencyCount": 0,
        "missedExpectedFindingCount": 0,
        "expectedInconsistent": 0,
        "expectedInsufficient": 0,
        "expectedNotComparable": 0,
        "detectedNotComparable": 0,
        "expectedConflict": 0,
        "detectedConflict": 0,
        "traceCompleteCount": 0,
    }

    for case_dir in _case_dirs(cases_root, split, prefixes):
        input_dir = case_dir / "input"
        labels_path = case_dir / "labels" / "expected_assessments.json"
        bundle = Bundle.load(input_dir)
        result = run_bundle(bundle, profile=profile)
        actual = _actual_map(result)
        expected = _expected_list(labels_path)
        expected_keys = set()
        tp = fp = fn = 0

        for item in expected:
            key = (item["ruleId"], _focus_key(item.get("focus", {})))
            expected_keys.add(key)
            expected_counts[item["status"]] = expected_counts.get(item["status"], 0) + 1
            metric["expectedFindings"] += 1
            if item["status"] == INC:
                metric["expectedInconsistent"] += 1
            elif item["status"] == INS:
                metric["expectedInsufficient"] += 1
            elif item["status"] == NC:
                metric["expectedNotComparable"] += 1
            if item["ruleId"] == "R06" and item["status"] == INC:
                metric["expectedConflict"] += 1
            actual_status = actual.get(key)
            if actual_status == item["status"]:
                tp += 1
                metric["detectedFindings"] += 1
                totals[item["ruleId"]]["tp"] += 1
                if item["status"] == NC:
                    metric["detectedNotComparable"] += 1
                if item["ruleId"] == "R06" and item["status"] == INC:
                    metric["detectedConflict"] += 1
            else:
                fn += 1
                metric["missedFindings"] += 1
                totals[item["ruleId"]]["fn"] += 1
                if actual_status is None or actual_status == PASS:
                    metric["missedExpectedFindingCount"] += 1
                else:
                    fp += 1
                    totals[item["ruleId"]]["fp"] += 1
                    if actual_status == INC:
                        metric["incorrectInconsistencyCount"] += 1

        for key, status in actual.items():
            actual_counts[status] = actual_counts.get(status, 0) + 1
            if status == PASS:
                continue
            if key not in expected_keys:
                fp += 1
                totals[key[0]]["fp"] += 1
                if status == INC:
                    metric["incorrectInconsistencyCount"] += 1

        # Trace completeness for non-consistent assessments.
        for assessment in result["assessments"]:
            if assessment["status"] == PASS:
                continue
            has_focus = bool(assessment.get("focus"))
            has_reason = bool(assessment.get("explanation"))
            has_detail = bool(assessment.get("checks") or assessment.get("missing"))
            if has_focus and has_reason and has_detail:
                metric["traceCompleteCount"] += 1

        per_case.append(
            {
                "caseId": case_dir.name,
                "bundleId": bundle.bundle_id,
                "expectedCount": len(expected),
                "actualNonConsistent": sum(1 for status in actual.values() if status != PASS),
                "tp": tp,
                "fp": fp,
                "fn": fn,
            }
        )

    per_rule = {}
    f1_values = []
    for rule, counts in totals.items():
        precision = counts["tp"] / (counts["tp"] + counts["fp"]) if counts["tp"] + counts["fp"] else 0.0
        recall = counts["tp"] / (counts["tp"] + counts["fn"]) if counts["tp"] + counts["fn"] else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_rule[rule] = {
            **counts,
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
        }
        if counts["tp"] + counts["fp"] + counts["fn"] > 0:
            f1_values.append(f1)

    all_tp = sum(v["tp"] for v in per_rule.values())
    all_fp = sum(v["fp"] for v in per_rule.values())
    all_fn = sum(v["fn"] for v in per_rule.values())
    precision = all_tp / (all_tp + all_fp) if all_tp + all_fp else 0.0
    recall = all_tp / (all_tp + all_fn) if all_tp + all_fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0

    actual_findings = sum(actual_counts[s] for s in (INC, INS, NC))
    metric["missedFindingRate"] = round(
        metric["missedExpectedFindingCount"] / metric["expectedFindings"], 4
    ) if metric["expectedFindings"] else 0.0
    metric["incorrectInconsistencyShare"] = round(
        metric["incorrectInconsistencyCount"] / actual_findings, 4
    ) if actual_findings else 0.0
    metric["notComparableAccuracy"] = round(
        metric["detectedNotComparable"] / metric["expectedNotComparable"], 4
    ) if metric["expectedNotComparable"] else 0.0
    metric["conflictRecall"] = round(
        metric["detectedConflict"] / metric["expectedConflict"], 4
    ) if metric["expectedConflict"] else 0.0
    metric["traceCompleteness"] = round(
        metric["traceCompleteCount"] / actual_findings, 4
    ) if actual_findings else 0.0
    metric["missedConflictCount"] = metric["expectedConflict"] - metric["detectedConflict"]

    case_ids = [case["caseId"] for case in per_case]
    claim_count = 0
    for case_id in case_ids:
        # Bundle loading is cheap; this keeps claim count explicit in the report.
        input_dir = cases_root / split / case_id / "input"
        claim_count += len(Bundle.load(input_dir).claims)

    return {
        "profile": profile,
        "split": split,
        "bundleCount": len(per_case),
        "claimCount": claim_count,
        "cases": per_case,
        "perRule": per_rule,
        "micro": {
            "tp": all_tp,
            "fp": all_fp,
            "fn": all_fn,
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
        },
        "macroF1": round(sum(f1_values) / len(f1_values), 4) if f1_values else 0.0,
        "actualCounts": actual_counts,
        "expectedCounts": expected_counts,
        "constructMetrics": metric,
    }


def benchmark(cases_root: str | Path, split: str = "test", profiles: list[str] | None = None,
              prefixes: tuple[str, ...] | None = None) -> dict:
    root = Path(cases_root)
    profiles = profiles or list(PROFILES)
    results = {profile: evaluate_profile(root, split, profile, prefixes) for profile in profiles}
    return {"split": split, "profiles": results}
