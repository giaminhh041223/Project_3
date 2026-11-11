"""Verify the v3 TBox subset and pin manifest (V1.1).

Fails when:
- a pinned source is missing or its SHA-256 no longer matches the manifest;
- a stub file (0 classes) is used as the source of a term;
- a term is absent from the subset, lacks a copied definition, or is label-only;
- the recorded provenance (file + sha) is wrong;
- the subset graph hash / triple count drifted from the manifest;
- a closed-track term (StateOfHealth / StateOfCharge) appears as an ontology class.

Usage: python v3/tbox/verify_v3_subset.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

from rdflib import Graph, OWL, RDF, RDFS, SKOS, URIRef, Namespace
from rdflib.compare import to_canonical_graph

ROOT = Path(__file__).resolve().parents[2]
UP = ROOT / "v2" / "tbox" / "upstream"
TBOX = ROOT / "v3" / "tbox"
BEV = Namespace("urn:bev:v3:")
EMMO = Namespace("https://w3id.org/emmo#")
DEFS = [
    SKOS.definition, RDFS.comment,
    EMMO["EMMO_967080e5_2f42_4eb2_a3a9_c58143e835f9"],
    EMMO["EMMO_c7b62dd7_063a_4c2a_8504_42f7264ba83f"],
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def graph_hash(g: Graph) -> str:
    lines = sorted(line for line in to_canonical_graph(g).serialize(format="nt").splitlines() if line.strip())
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()


def main() -> int:
    failures: list[str] = []
    pins = json.loads((TBOX / "onto_pins_v3.json").read_text(encoding="utf-8"))
    manifest = json.loads((TBOX / "subset_v3_manifest.json").read_text(encoding="utf-8"))
    g = Graph()
    g.parse(TBOX / "subset_v3.ttl")

    by_file = {}
    for src in pins["sources"]:
        path = UP / src["file"]
        if not path.exists():
            failures.append(f"missing pin: {src['file']}")
            continue
        if sha256(path) != src["sha256"]:
            failures.append(f"sha mismatch: {src['file']}")
        by_file[src["file"]] = src

    if len(g) != manifest["triples"]:
        failures.append(f"triples {len(g)} != manifest {manifest['triples']}")
    if graph_hash(g) != manifest["graphSha256"]:
        failures.append("subset graph hash mismatch")

    for term in pins["terms"]:
        iri = URIRef(term["term"])
        src = by_file.get(term["sourceFile"])
        if src is None:
            failures.append(f"term source not pinned: {term['prefLabel']}")
            continue
        if src["isImportStub"] or src["classes"] == 0:
            failures.append(f"term sourced from stub file: {term['prefLabel']} <- {src['file']}")
        if (iri, RDF.type, OWL.Class) not in g:
            failures.append(f"term not owl:Class in subset: {term['prefLabel']}")
        if not any((iri, p, None) in g for p in DEFS):
            failures.append(f"no definition copied for {term['prefLabel']}")
        if term["definitionStatus"] != "defined":
            failures.append(f"label-only term not allowed: {term['prefLabel']}")
        prov = list(g.objects(iri, BEV.derivedFromFile))
        if not prov or str(prov[0]) != term["sourceFile"]:
            failures.append(f"provenance file wrong/missing: {term['prefLabel']}")
        shas = list(g.objects(iri, BEV.sourceSha256))
        if not shas or str(shas[0]) != src["sha256"]:
            failures.append(f"provenance sha wrong/missing: {term['prefLabel']}")

    closed = {"stateofhealth", "stateofcharge", "soh", "soc"}
    for cls in g.subjects(RDF.type, OWL.Class):
        for p in (SKOS.prefLabel, RDFS.label):
            for o in g.objects(cls, p):
                norm = "".join(ch for ch in str(o).lower() if ch.isalnum())
                if norm in closed:
                    failures.append(f"closed-track term present in subset: {o}")

    print(f"sources={len(pins['sources'])} terms={len(pins['terms'])} triples={len(g)}")
    print(f"stub files: {[s['file'] for s in pins['sources'] if s['isImportStub']]}")
    print(f"Failures: {len(failures)}")
    for item in failures:
        print(" -", item)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
