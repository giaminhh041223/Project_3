"""Verify W1.3 mapping_v2.csv at axiom level, rev.2."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

from rdflib import Graph, OWL, RDFS, URIRef

ROOT = Path(__file__).resolve().parents[2]
TBOX = ROOT / "v2" / "tbox"
UP = TBOX / "upstream"

SOURCE_FILES = {
    "BTO": "v2/tbox/bto_subset.ttl",
    "BTO-legacy": "v2/tbox/bto_subset.ttl",
    "BattINFO-BDO": "v2/tbox/battinfo_bdo_subset.ttl",
}
TARGET_FILES = {
    "EMMO": ("v2/tbox/upstream/emmo_1.0.2.ttl", "1.0.2"),
    "CHAMEO": ("v2/tbox/upstream/chameo_1.0.0.ttl", "1.0.0"),
}
BDO_FILES = {
    "v2/tbox/upstream/bdo_0.21.0_modules/battery-reference.ttl",
    "v2/tbox/upstream/bdo_0.21.0_modules/battery-testing.ttl",
    "v2/tbox/upstream/bdo_0.21.0_modules/battery-products.ttl",
}
EDO_REFERENCE = "v2/tbox/upstream/edo_0.39.0_reference_electrochemistry-reference.ttl"
PREDICATES = {
    "subClassOf": RDFS.subClassOf,
    "equivalentClass": OWL.equivalentClass,
    "subPropertyOf": RDFS.subPropertyOf,
    "equivalentProperty": OWL.equivalentProperty,
}
REVIEW_STATES = {"proposed", "accepted", "rejected", "deferred", "needs_review"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stable_id(source: str, relation: str, target: str) -> str:
    raw = f"{source}|{relation}|{target}".encode("utf-8")
    return "M-" + hashlib.sha1(raw).hexdigest()[:10]


def main() -> int:
    path = TBOX / "mapping_v2.csv"
    rows = list(csv.DictReader(path.open(encoding="utf-8-sig", newline="")))
    failures: list[str] = []
    if not (30 <= len(rows) <= 50):
        failures.append(f"row count {len(rows)} outside 30-50")

    source_graphs = {k: Graph() for k in SOURCE_FILES}
    for stack, rel in SOURCE_FILES.items():
        source_graphs[stack].parse(ROOT / rel)
    target_graphs = {}
    for stack, (rel, _) in TARGET_FILES.items():
        g = Graph(); g.parse(ROOT / rel); target_graphs[stack] = g
    for rel in BDO_FILES:
        g = Graph(); g.parse(ROOT / rel); target_graphs[rel] = g
    edo = Graph()
    edo.parse(ROOT / EDO_REFERENCE)

    bridge = {}
    bridge_path = TBOX / "bridge_candidates.csv"
    if bridge_path.exists():
        for r in csv.DictReader(bridge_path.open(encoding="utf-8-sig", newline="")):
            bridge[r["legacy_iri"]] = r

    ids = set()
    for row in rows:
        rid = row.get("mapping_id", "?")
        expected_id = stable_id(row.get("source_iri", ""), row.get("relation", ""), row.get("target_iri", ""))
        if not re.fullmatch(r"M-[a-f0-9]{10}", rid) or rid != expected_id:
            failures.append(f"{rid}: bad/unstable mapping_id (expected {expected_id})")
        if rid in ids:
            failures.append(f"{rid}: duplicate mapping_id")
        ids.add(rid)
        for field in ("source_iri", "source_stack", "source_file", "relation", "target_iri", "target_stack", "target_file", "target_version", "test", "derivation", "review_status"):
            if not row.get(field):
                failures.append(f"{rid}: empty {field}")
        if row.get("review_status") not in REVIEW_STATES:
            failures.append(f"{rid}: bad review_status")
        if row.get("review_status") == "accepted" and not row.get("reviewer"):
            failures.append(f"{rid}: accepted without reviewer")
        if not row.get("target_label"):
            failures.append(f"{rid}: empty target_label")
        expected_source_file = SOURCE_FILES.get(row.get("source_stack"))
        if expected_source_file and row.get("source_file") != expected_source_file:
            failures.append(f"{rid}: source_file mismatch for stack")

        src = source_graphs.get(row.get("source_stack"))
        if src is None or not any(src.predicate_objects(URIRef(row.get("source_iri", "")))):
            failures.append(f"{rid}: source not in subset")
            continue

        derivation = row.get("derivation", "")
        if derivation == "asserted":
            pred = PREDICATES.get(row.get("relation"))
            if pred is None:
                failures.append(f"{rid}: bad relation")
            elif not (URIRef(row["source_iri"]), pred, URIRef(row["target_iri"])) in src:
                failures.append(f"{rid}: asserted triple missing")
            if row.get("test") != "relation_asserted":
                failures.append(f"{rid}: test not relation_asserted")
        elif derivation.startswith("alias_canonical:"):
            alias = URIRef(derivation.split(":", 1)[1])
            if row.get("relation") == "subClassOf":
                pred, equiv = RDFS.subClassOf, OWL.equivalentClass
            elif row.get("relation") == "subPropertyOf":
                pred, equiv = RDFS.subPropertyOf, OWL.equivalentProperty
            else:
                failures.append(f"{rid}: alias relation not subClassOf/subPropertyOf")
                pred = equiv = None
            if pred is not None and not (URIRef(row["source_iri"]), pred, alias) in src:
                failures.append(f"{rid}: alias source edge missing")
            if equiv is not None and not (alias, equiv, URIRef(row["target_iri"])) in src:
                failures.append(f"{rid}: alias equivalence edge missing")
            if row.get("test") != "alias_equivalence":
                failures.append(f"{rid}: test not alias_equivalence")
        elif derivation == "bridge_candidate":
            if row.get("relation") != "deferred":
                failures.append(f"{rid}: bridge relation not deferred")
            if row.get("test") not in {"deferred_unpinned_target", "bridge_target_defined"}:
                failures.append(f"{rid}: bridge test mismatch")
            if row.get("review_status") not in {"deferred", "needs_review"}:
                failures.append(f"{rid}: bridge review_status mismatch")
            expected_test = "deferred_unpinned_target" if row.get("review_status") == "deferred" else "bridge_target_defined"
            if row.get("test") != expected_test:
                failures.append(f"{rid}: bridge test/status mismatch")
            if row.get("test") == "deferred_unpinned_target":
                if row.get("target_file") != "unpinned":
                    failures.append(f"{rid}: deferred target_file not unpinned")
                if row.get("target_stack") != "EDO-unpinned" or row.get("target_version") != "0.31.1/0.39":
                    failures.append(f"{rid}: deferred bridge target stack/version mismatch")
                if row.get("semantic_flag") != "unpinned_target":
                    failures.append(f"{rid}: deferred bridge semantic_flag mismatch")
            else:
                if row.get("target_file") != EDO_REFERENCE or row.get("target_stack") != "EDO" or row.get("target_version") != "0.39.0":
                    failures.append(f"{rid}: pinned bridge target file/stack/version mismatch")
                if not any(edo.predicate_objects(URIRef(row.get("target_iri", "")))):
                    failures.append(f"{rid}: pinned bridge target not defined in EDO reference")
                if "bridge_unverified" not in row.get("semantic_flag", "") or "derived_source_label" not in row.get("semantic_flag", ""):
                    failures.append(f"{rid}: pinned bridge semantic flags missing")
            b = bridge.get(row.get("source_iri"))
            if not b:
                failures.append(f"{rid}: bridge source missing")
            else:
                expected_status = "unresolved_pin_gap" if row.get("review_status") == "deferred" else "needs_w1_3_review"
                if b.get("status") != expected_status:
                    failures.append(f"{rid}: bridge status mismatch")
                if b.get("pinned_candidate") != row.get("target_iri"):
                    failures.append(f"{rid}: bridge candidate mismatch")
                expected_defined = "false" if row.get("review_status") == "deferred" else "true"
                if b.get("candidate_defined") != expected_defined:
                    failures.append(f"{rid}: bridge candidate_defined mismatch")
        else:
            failures.append(f"{rid}: unknown derivation")

        if row.get("derivation") != "bridge_candidate":
            stack = row.get("target_stack")
            if stack in TARGET_FILES:
                expected_file, expected_version = TARGET_FILES[stack]
                if row.get("target_file") != expected_file or row.get("target_version") != expected_version:
                    failures.append(f"{rid}: target file/version mismatch")
                g = target_graphs[stack]
            elif stack == "BDO":
                if row.get("target_file") not in BDO_FILES or row.get("target_version") != "0.21.0":
                    failures.append(f"{rid}: BDO target file/version mismatch")
                g = target_graphs.get(row.get("target_file"))
            else:
                failures.append(f"{rid}: unknown target stack")
                g = None
            if g is not None and not any(g.predicate_objects(URIRef(row["target_iri"]))):
                failures.append(f"{rid}: target not in pinned file")
            if not row.get("definition"):
                failures.append(f"{rid}: empty definition")
            if row["target_iri"].startswith(("https://w3id.org/emmo/domain/battery/battery#", "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#")):
                failures.append(f"{rid}: legacy target not allowed")

    manifest = json.loads((TBOX / "mapping_manifest.json").read_text(encoding="utf-8"))
    if manifest.get("rowCount") != len(rows):
        failures.append("manifest rowCount mismatch")
    if manifest.get("mappingSha256") != sha256(path):
        failures.append("manifest mappingSha256 mismatch")
    if manifest.get("buildScriptSha256") != sha256(Path(__file__).resolve().parent / "build_mapping.py"):
        failures.append("manifest buildScriptSha256 mismatch")
    if manifest.get("reviewStatus") != dict(__import__("collections").Counter(r["review_status"] for r in rows)):
        failures.append("manifest reviewStatus mismatch")
    for key, rel in {"bto_subset": "v2/tbox/bto_subset.ttl", "battinfo_bdo_subset": "v2/tbox/battinfo_bdo_subset.ttl", "emmo": "v2/tbox/upstream/emmo_1.0.2.ttl", "chameo": "v2/tbox/upstream/chameo_1.0.0.ttl", "edo_reference": EDO_REFERENCE, "bdo_products": "v2/tbox/upstream/bdo_0.21.0_modules/battery-products.ttl", "bridge_candidates": "v2/tbox/bridge_candidates.csv", "bdo_reference": "v2/tbox/upstream/bdo_0.21.0_modules/battery-reference.ttl", "bdo_testing": "v2/tbox/upstream/bdo_0.21.0_modules/battery-testing.ttl"}.items():
        if manifest.get("inputSha256", {}).get(key) != sha256(ROOT / rel):
            failures.append(f"manifest input hash mismatch: {key}")

    print(f"mapping rows: {len(rows)}")
    print(f"derivations: {sorted({r['derivation'].split(':')[0] for r in rows})}")
    print(f"review: {sorted({r['review_status'] for r in rows})}")
    print(f"Failures: {len(failures)}")
    for item in failures:
        print(" -", item)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
