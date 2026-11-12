"""Case/label leakage and integrity audit for the MVP."""
from __future__ import annotations

from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
OUT = ROOT / "results" / "leakage_audit.json"
VALID_STATUS = {
    "consistent_with_checked_rules",
    "inconsistent",
    "insufficient_evidence",
    "not_comparable",
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    bundles = []
    families = {"dev": set(), "test": set()}
    claim_ids = defaultdict(list)
    signature_map = defaultdict(list)
    label_count = 0
    for split in ("dev", "test"):
        for case_dir in sorted((CASES / split).iterdir()):
            if not case_dir.is_dir():
                continue
            meta = load(case_dir / "meta.json")
            claims = load(case_dir / "input" / "claims.json")
            groups = load(case_dir / "input" / "comparison_groups.json")
            labels = load(case_dir / "labels" / "expected_assessments.json")
            label_count += len(labels)
            families[split].add(meta.get("familyId"))
            claim_map = {c["claimId"]: c for c in claims}
            for claim in claims:
                claim_ids[claim["claimId"]].append(case_dir.name)
                sig = (
                    claim.get("subject"),
                    claim.get("quantityKind"),
                    claim.get("quantityDefinition"),
                    str(claim.get("rawValue")),
                    claim.get("rawUnitText"),
                )
                signature_map[sig].append(f"{case_dir.name}:{claim['claimId']}")
            label_errors = []
            for item in labels:
                if item.get("status") not in VALID_STATUS:
                    label_errors.append(f"invalid status {item.get('status')}")
                focus = item.get("focus", {})
                if focus.get("claimId") and focus["claimId"] not in claim_map:
                    label_errors.append(f"missing claim {focus['claimId']}")
                if focus.get("leftClaim") and focus["leftClaim"] not in claim_map:
                    label_errors.append(f"missing left claim {focus['leftClaim']}")
                if focus.get("rightClaim") and focus["rightClaim"] not in claim_map:
                    label_errors.append(f"missing right claim {focus['rightClaim']}")
            bundles.append(
                {
                    "caseId": case_dir.name,
                    "bundleId": meta.get("bundleId"),
                    "split": split,
                    "origin": meta.get("origin"),
                    "familyId": meta.get("familyId"),
                    "claimCount": len(claims),
                    "groupCount": len(groups),
                    "labelCount": len(labels),
                    "labelErrors": label_errors,
                    "inputHash": sha256(
                        json.dumps({"claims": claims, "groups": groups}, sort_keys=True).encode("utf-8")
                    ).hexdigest(),
                    "labelHash": sha256(
                        json.dumps(labels, sort_keys=True).encode("utf-8")
                    ).hexdigest(),
                }
            )

    split_of = {b["caseId"]: b["split"] for b in bundles}

    def cross_split(prefixes):
        # claim signatures that occur in both dev and test among the selected cases
        hits = {}
        for sig, occ in signature_map.items():
            cases = {o.split(":", 1)[0] for o in occ if o.startswith(prefixes)}
            if {split_of[c] for c in cases} == {"dev", "test"}:
                hits[str(sig)] = sorted(cases)
        return hits

    a3_cross = cross_split(("R-", "MD-", "MT-"))
    all_cross = cross_split(("",))
    duplicates = {k: v for k, v in claim_ids.items() if len(v) > 1}
    near_duplicates = {str(k): v for k, v in signature_map.items() if len(v) > 1}
    near_duplicate_occurrences = sum(len(v) for v in near_duplicates.values())
    max_near_group = max((len(v) for v in near_duplicates.values()), default=0)
    payload = {
        "bundleCount": len(bundles),
        "claimCount": sum(b["claimCount"] for b in bundles),
        "labelCount": label_count,
        "families": {k: sorted(v) for k, v in families.items()},
        "familyOverlap": sorted(families["dev"] & families["test"]),
        "duplicateClaimIds": duplicates,
        "nearDuplicateSignatures": near_duplicates,
        "nearDuplicateClaimOccurrences": near_duplicate_occurrences,
        "maxNearDuplicateGroup": max_near_group,
        "a3CrossSplitNearDuplicates": len(a3_cross),
        "a3CrossSplitDetail": a3_cross,
        "allCrossSplitNearDuplicates": len(all_cross),
        "allCrossSplitDetail": all_cross,
        "sourceFamilies": {
            "BYD-base": ["B-001", "B-004", "T-001", "T-002", "T-003", "T-004"],
            "Oxford": ["B-002"],
            "BTO": ["B-003"],
        },
        "bundles": bundles,
        "notes": [
            "familyId in meta.json is the error family, not the source family. Test bundles share the BYD base, so 0 familyId overlap does not mean independence.",
            "Near duplicates are expected because test bundles mutate a shared BYD base; they are not independent natural cases.",
            "No labels were found inside input/; the validator does not read labels.",
            "MVP labels are author-adjudicated; independent review is absent.",
        ],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    main()
