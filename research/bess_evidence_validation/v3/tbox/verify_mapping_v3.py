"""Verify mapping_v3.csv + local_fields_v3.csv (V1.2 technical audit, no human IR).

Checks
- every target IRI is an owl:Class in `subset_v3.ttl`;
- evidence string is present, mentions the target label, and came from the pinned file;
- stack is consistent with the source file (BDO vs EDO), no mixed-stack row;
- source SHA-256 matches `onto_pins_v3.json`;
- mapping_id recomputes from concept|relation|target;
- relations are only exact/close, and every `close` row explains itself;
- no SoC/SoH target; no duplicate concept;
- local fields have a reason and match the manifest count.

Usage: python v3/tbox/verify_mapping_v3.py
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from rdflib import Graph, OWL, URIRef

ROOT = Path(__file__).resolve().parents[2]
TBOX = ROOT / "v3" / "tbox"
CLOSED_TERMS = {"stateofhealth", "stateofcharge", "soh", "soc"}


def mapping_id(concept: str, relation: str, target: str) -> str:
    return "M3-" + hashlib.sha1(f"{concept}|{relation}|{target}".encode()).hexdigest()[:10]


def main() -> int:
    failures: list[str] = []
    subset = Graph()
    subset.parse(TBOX / "subset_v3.ttl")
    pins = json.loads((TBOX / "onto_pins_v3.json").read_text(encoding="utf-8"))
    sha_by_file = {s["file"]: s["sha256"] for s in pins["sources"]}
    manifest = json.loads((TBOX / "mapping_v3_manifest.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader((TBOX / "mapping_v3.csv").open(encoding="utf-8", newline="")))

    if len(rows) != manifest["rows"]:
        failures.append(f"row count {len(rows)} != manifest {manifest['rows']}")

    concepts = set()
    targets = set()
    for r in rows:
        iri = URIRef(r["target_iri"])
        if (iri, None, OWL.Class) not in subset:
            failures.append(f"target not an owl:Class in subset: {r['target_label']}")
        if not r["evidence"].strip():
            failures.append(f"empty evidence: {r['target_label']}")
        if r["target_label"].lower() not in r["evidence"].lower():
            failures.append(f"evidence does not mention label: {r['target_label']}")
        expected_stack = "BDO" if r["source_file"].startswith("bdo_") else "EDO" if r["source_file"].startswith("edo_") else "?"
        if r["stack"] != expected_stack:
            failures.append(f"stack mismatch {r['concept_id']}: {r['stack']} vs {expected_stack}")
        if sha_by_file.get(r["source_file"]) != r["source_sha256"]:
            failures.append(f"source sha mismatch: {r['concept_id']}")
        if r["mapping_id"] != mapping_id(r["concept_id"], r["relation"], r["target_iri"]):
            failures.append(f"mapping_id drift: {r['concept_id']}")
        if r["relation"] not in {"exact", "close"}:
            failures.append(f"invalid relation {r['concept_id']}: {r['relation']}")
        if not r.get("mapping_basis"):
            failures.append(f"missing mapping_basis: {r['concept_id']}")
        if r["relation"] == "close" and len(r["notes"]) < 40:
            failures.append(f"close mapping without rationale: {r['concept_id']}")
        if any(t in r["target_label"].lower().replace(" ", "") for t in CLOSED_TERMS):
            failures.append(f"closed-track target: {r['target_label']}")
        if r["concept_id"] in concepts:
            failures.append(f"duplicate concept: {r['concept_id']}")
        concepts.add(r["concept_id"])
        if r["target_iri"] in targets:
            failures.append(f"duplicate target: {r['target_label']}")
        targets.add(r["target_iri"])

    locals_ = list(csv.DictReader((TBOX / "local_fields_v3.csv").open(encoding="utf-8", newline="")))
    if len(locals_) != manifest["localFieldCount"]:
        failures.append(f"local fields {len(locals_)} != manifest {manifest['localFieldCount']}")
    for row in locals_:
        if not row["reasonNoOntologyTerm"].strip():
            failures.append(f"local field without reason: {row['field']}")
        if not row["decision"].strip():
            failures.append(f"local field without decision: {row['field']}")

    by_stack = {s: sum(1 for r in rows if r["stack"] == s) for s in ("BDO", "EDO")}
    by_rel = {rel: sum(1 for r in rows if r["relation"] == rel) for rel in ("exact", "close")}
    print(f"rows={len(rows)} byStack={by_stack} byRelation={by_rel} localFields={len(locals_)}")
    print(f"Failures: {len(failures)}")
    for item in failures:
        print(" -", item)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
