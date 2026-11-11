"""Write W1.4 review outputs from audit_findings.json (AI-assisted audit, not human IR).

1. reviews/W1.4/audit_sheet.csv  — one row per mapping row, reviewer marked AI-assisted.
2. tbox/mapping_v2.csv           — review_status / reviewer / review_notes filled after audit.
3. tbox/mapping_manifest.json    — mappingSha256 + reviewStatus re-synced; pre-review values kept in the report.

Bridge rows keep review_status in {deferred, needs_review} because verify_mapping.py enforces that
pairing; the audit rejection of the Fixture row is recorded in reviewer_decision + review_notes.
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[3]
MAPPING = ROOT / "v2" / "tbox" / "mapping_v2.csv"
MANIFEST = ROOT / "v2" / "tbox" / "mapping_manifest.json"
REVIEWER = "AI-assisted technical audit (Qoder agent) - not human IR"
STATUS_AFTER = {
    "accepted": "accepted",
    "needs_review": "needs_review",
    "rejected": "needs_review",  # CSV vocabulary has no rejected slot for bridge rows
}


def main() -> int:
    findings = json.loads((HERE / "audit_findings.json").read_text(encoding="utf-8"))["rows"]
    verdict = {f["mapping_id"]: f for f in findings}
    rows = list(csv.DictReader(MAPPING.open(encoding="utf-8-sig", newline="")))

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    current_sha = hashlib.sha256(MAPPING.read_bytes()).hexdigest()
    if current_sha != manifest["mappingSha256"] and not (HERE / "mapping_v2.pre_audit.csv").exists():
        print(f"ABORT: mapping_v2.csv sha {current_sha[:12]} != manifest {manifest['mappingSha256'][:12]}")
        return 1
    backup = HERE / "mapping_v2.pre_audit.csv"
    if not backup.exists():
        backup.write_bytes(MAPPING.read_bytes())
        print(f"pre-audit copy written: {backup.name} sha256={current_sha[:16]}")

    with (HERE / "audit_sheet.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(
            [
                "mapping_id", "source_label", "target_label", "relation", "derivation",
                "semantic_flag", "review_status", "reviewer_decision", "reviewer", "notes",
            ]
        )
        for row in rows:
            f = verdict[row["mapping_id"]]
            writer.writerow(
                [
                    row["mapping_id"],
                    row["source_label"],
                    row["target_label"],
                    row["relation"],
                    row["derivation"],
                    row["semantic_flag"],
                    STATUS_AFTER[f["reviewer_decision"]] if f["review_status_before"] != "deferred" else "deferred",
                    f["reviewer_decision"],
                    REVIEWER,
                    " | ".join(filter(None, [f["decision_note"], "; ".join(f["issues"]), "; ".join(f["notes"])])),
                ]
            )

    for row in rows:
        f = verdict[row["mapping_id"]]
        before = row["review_status"]
        after = STATUS_AFTER[f["reviewer_decision"]] if before != "deferred" else "deferred"
        row["review_status"] = after
        row["reviewer"] = REVIEWER
        row["review_notes"] = " | ".join(filter(None, [f["decision_note"], "; ".join(f["issues"])]))
    fieldnames = list(rows[0].keys())
    with MAPPING.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["review_status"]] = counts.get(row["review_status"], 0) + 1
    manifest["reviewStatusPreAudit"] = {"proposed": 45, "deferred": 4, "needs_review": 1}
    manifest["reviewStatus"] = counts
    manifest["mappingSha256"] = hashlib.sha256(MAPPING.read_bytes()).hexdigest()
    manifest["mappingReview"] = {
        "audit": "v2/reviews/W1.4/mapping_review.md",
        "reviewer": REVIEWER,
        "humanIRSigned": False,
        "decisions": dict(Counter(f["reviewer_decision"] for f in findings)),
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"reviewStatus": counts, "decisions": manifest["mappingReview"]["decisions"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
