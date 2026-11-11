"""Evaluate B0P six structural checks at claim level against claim-level labels."""
from __future__ import annotations

from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bev.engine import run_bundle
from bev.model import Bundle
from bev.rules import PASS
from bev.structural_baseline import run_structural_six


def claim_expected(labels: list[dict]) -> set[str]:
    result = set()
    for item in labels:
        focus = item.get("focus", {})
        if focus.get("claimId") and item.get("ruleId") in {"R01", "R02", "R03", "R04"}:
            result.add(focus["claimId"])
    return result


def main() -> None:
    rows = []
    total = {"tp": 0, "fp": 0, "fn": 0}
    for case_dir in sorted((ROOT / "cases" / "test").iterdir()):
        if not case_dir.is_dir():
            continue
        bundle = Bundle.load(case_dir / "input")
        labels = json.loads((case_dir / "labels" / "expected_assessments.json").read_text(encoding="utf-8"))
        expected = claim_expected(labels)
        b0p = {
            a["focus"]["claimId"]
            for a in run_structural_six(bundle)
            if a["status"] != PASS
        }
        b3 = {
            a["focus"]["claimId"]
            for a in run_bundle(bundle, "B3")["assessments"]
            if a["ruleId"] in {"R01", "R02", "R03", "R04"}
            and a["status"] != PASS
            and a.get("focus", {}).get("claimId")
        }
        for name, actual in (("B0P", b0p), ("B3", b3)):
            tp = len(expected & actual)
            fp = len(actual - expected)
            fn = len(expected - actual)
            if name == "B0P":
                total["tp"] += tp
                total["fp"] += fp
                total["fn"] += fn
            rows.append(
                {
                    "caseId": case_dir.name,
                    "profile": name,
                    "expectedClaims": sorted(expected),
                    "detectedClaims": sorted(actual),
                    "tp": tp,
                    "fp": fp,
                    "fn": fn,
                }
            )
    precision = total["tp"] / (total["tp"] + total["fp"]) if total["tp"] + total["fp"] else 0.0
    recall = total["tp"] / (total["tp"] + total["fn"]) if total["tp"] + total["fn"] else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    payload = {
        "profile": "B0P",
        "level": "claim",
        "scope": "R01-R04 claim findings; pair findings excluded",
        "cases": rows,
        "micro": {
            "tp": total["tp"],
            "fp": total["fp"],
            "fn": total["fn"],
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
        },
        "notes": [
            "B0P checks S01-S06 only; it does not check unit dimension, entity hierarchy, evidence profile or comparability.",
            "B3 claim-level is reported for context, not as a rule-matched comparator.",
        ],
    }
    out = ROOT / "results" / "E1" / "structural_baseline.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
