"""Minimal mutation generator for hold-out operator checks.

Inputs only: this script intentionally does not write expected labels.
"""
from __future__ import annotations

import copy
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "cases" / "dev" / "B-001" / "input"
OUT = ROOT / "cases" / "holdout" / "H-001"


OPERATORS = {
    "invalid_quantity_definition": lambda claim: {**claim, "quantityDefinition": "measured"},
    "value_shift": lambda claim: {**claim, "rawValue": round(float(claim["rawValue"]) * 1.03, 6)},
}


def mutate_claim(claim: dict, operator: str) -> dict:
    if operator not in OPERATORS:
        raise ValueError(f"unknown operator: {operator}")
    return copy.deepcopy(OPERATORS[operator](copy.deepcopy(claim)))


def build_holdout() -> Path:
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(BASE, OUT / "input")
    manifest_path = OUT / "input" / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["bundleId"] = "H-001"
    manifest["notes"] = "Generated hold-out input; no labels."
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    claims_path = OUT / "input" / "claims.json"
    claims = json.loads(claims_path.read_text(encoding="utf-8"))
    for claim in claims:
        if claim["claimId"] == "byd-stack-usable-energy":
            claim.update(mutate_claim(claim, "invalid_quantity_definition"))
        if claim["claimId"] == "byd-module-usable-energy":
            claim.update(mutate_claim(claim, "value_shift"))
    claims_path.write_text(json.dumps(claims, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT / "meta.json").write_text(
        json.dumps(
            {
                "caseId": "H-001",
                "bundleId": "H-001",
                "origin": "synthetic",
                "stratum": "holdout",
                "split": "holdout",
                "familyId": "byd-holdout",
                "labeler": None,
                "independentReview": False,
                "operators": list(OPERATORS),
                "note": "Generated input only; intentionally no labels.",
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return OUT


if __name__ == "__main__":
    print(build_holdout())
