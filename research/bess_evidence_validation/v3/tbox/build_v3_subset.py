"""Build the v3 TBox subset from the pinned ontology files (V1.1).

Plan reference: `plan/v3/01_WBS.md` V1.1 — output `v3/tbox/onto_pins_v3.json` and a
v3 subset; acceptance: terms actually used have a definition in a pinned file
(not a stub), with hash + slice.  This resolves A3/A5 of v2 W1.4 *for v3* without
touching `v2/`:

- A3: the real EDO 0.39 reference module is used as the source of `Electrode` and
  `ElectrochemicalDegradationPhenomenon`; the 28-triple `edo_0.39.0_electrochemistry.ttl`
  is recorded as an import stub (`definesDomainTerms: false`), not as a term source.
- A5: `onto_pins_v3.json` carries `definesDomainTerms` per file so "verified hash"
  is never confused with "term resolvable".

Selection is by (file, prefLabel) and fails loudly if a label is missing, so a pin
upgrade cannot silently drop a term.  Outputs:

  v3/tbox/onto_pins_v3.json        source pins, hashes, stub flags, terms used
  v3/tbox/subset_v3.ttl            definitions copied from the pins (with provenance)
  v3/tbox/subset_v3_manifest.json  counts, graph hash, per-term source/definition

Usage: python v3/tbox/build_v3_subset.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from rdflib import BNode, Graph, OWL, RDF, RDFS, SKOS, URIRef, Literal, Namespace
from rdflib.compare import to_canonical_graph

ROOT = Path(__file__).resolve().parents[2]
UP = ROOT / "v2" / "tbox" / "upstream"
OUT = ROOT / "v3" / "tbox"
BEV = Namespace("urn:bev:v3:")

# source file -> role.  Only these files may be term sources.
SOURCES = {
    "emmo_1.0.2.ttl": ("EMMO core (shared classes/properties)", False),
    "edo_0.39.0_reference_electrochemistry-reference.ttl": ("EDO 0.39 reference module (real terms)", False),
    "edo_0.39.0_reference_electrochemistry-quantities.ttl": ("EDO 0.39 reference quantities", False),
    "edo_0.39.0_electrochemistry.ttl": ("EDO 0.39 root/import stub (28 triples, 0 class)", True),
    "bdo_0.21.0_modules/battery-testing.ttl": ("BDO 0.21 testing module", False),
    "bdo_0.21.0_modules/battery-reference.ttl": ("BDO 0.21 reference module", False),
    "bdo_0.21.0_battery-quantities.ttl": ("BDO 0.21 quantities", False),
    "chameo_1.0.0.ttl": ("CHAMEO 1.0.0 characterisation methodology", False),
    "bto_c4bcc825.ttl": ("BTO c4bcc825", False),
    "qudt_3.5.3/unit_A-HR.ttl": ("QUDT ampere-hour unit instance", False),
    "qudt_3.5.3/unit_OHM.ttl": ("QUDT ohm unit instance", False),
}

# term selection: (source file, prefLabel, required_definition)
SELECT = [
    ("edo_0.39.0_reference_electrochemistry-reference.ttl", "Electrode", True),
    ("edo_0.39.0_reference_electrochemistry-reference.ttl", "ElectrochemicalDegradationPhenomenon", True),
    ("edo_0.39.0_reference_electrochemistry-reference.ttl", "CapacityFade", True),
    ("edo_0.39.0_reference_electrochemistry-quantities.ttl", "Capacity", True),
    ("edo_0.39.0_reference_electrochemistry-quantities.ttl", "InternalResistance", True),
    ("edo_0.39.0_reference_electrochemistry-quantities.ttl", "CapacityFadeRate", False),
    ("edo_0.39.0_reference_electrochemistry-quantities.ttl", "DCInternalResistance", False),
    ("bdo_0.21.0_modules/battery-testing.ttl", "BatteryCycling", True),
    ("bdo_0.21.0_modules/battery-testing.ttl", "BatteryTest", True),
    ("bdo_0.21.0_modules/battery-testing.ttl", "BatteryMeasurement", True),
    ("bdo_0.21.0_modules/battery-testing.ttl", "BatteryMeasurementResult", True),
    ("bdo_0.21.0_modules/battery-reference.ttl", "Battery", True),
    ("bdo_0.21.0_modules/battery-reference.ttl", "BatteryCell", True),
    ("bdo_0.21.0_modules/battery-reference.ttl", "BatteryModule", True),
    ("bdo_0.21.0_modules/battery-reference.ttl", "BatteryPack", True),
    ("bdo_0.21.0_modules/battery-reference.ttl", "BatterySystem", True),
]

DEF_PREDICATES = [
    SKOS.definition,
    RDFS.comment,
    Namespace("https://w3id.org/emmo#")["EMMO_967080e5_2f42_4eb2_a3a9_c58143e835f9"],  # elucidation
    Namespace("https://w3id.org/emmo#")["EMMO_c7b62dd7_063a_4c2a_8504_42f7264ba83f"],  # alternative definition
]
EMMO = Namespace("https://w3id.org/emmo#")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def defs_of(g: Graph, node) -> list[str]:
    out: list[str] = []
    for p in DEF_PREDICATES:
        out += [str(o) for o in g.objects(node, p)]
    return out


def closure(g: Graph, node, out: Graph, seen: set) -> None:
    """Copy all triples with subject `node`; recurse into blank nodes (restrictions)."""
    if node in seen:
        return
    seen.add(node)
    for p, o in g.predicate_objects(node):
        out.add((node, p, o))
        if isinstance(o, BNode):
            closure(g, o, out, seen)


def find_term(g: Graph, label: str):
    """Match prefLabel/rdfs:label ignoring language tag; require owl:Class."""
    for pred in (SKOS.prefLabel, RDFS.label):
        for s, o in g.subject_objects(pred):
            if str(o).strip().lower() == label.lower() and (s, RDF.type, OWL.Class) in g:
                return s
    return None


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    graphs = {rel: Graph() for rel in SOURCES}
    pins = {"schema": "bev-v3-onto-pins/1", "created": "2026-11-01", "sources": [], "terms": []}

    for rel, (role, stub) in SOURCES.items():
        path = UP / rel
        g = graphs[rel]
        g.parse(path)
        classes = len(list(g.subjects(None, OWL.Class)))
        pins["sources"].append({
            "file": rel, "role": role, "sha256": sha256(path),
            "triples": len(g), "classes": classes,
            "definesDomainTerms": classes > 0,
            "isImportStub": stub,
        })

    subset = Graph()
    for pfx, ns in (("bev", BEV), ("skos", SKOS), ("owl", OWL), ("rdfs", RDFS)):
        subset.bind(pfx, ns)

    missing = []
    for rel, label, required in SELECT:
        g = graphs[rel]
        term = find_term(g, label)
        if term is None:
            missing.append((rel, label))
            continue
        definitions = defs_of(g, term)
        closure(g, term, subset, set())
        subset.add((term, BEV.derivedFromFile, Literal(rel)))
        subset.add((term, BEV.sourceSha256, Literal(pins["sources"] and dict((s["file"], s["sha256"]) for s in pins["sources"])[rel])))
        subset.add((term, BEV.definitionStatus, Literal("defined" if definitions else "label-only")))
        pins["terms"].append({
            "term": str(term), "prefLabel": label, "sourceFile": rel,
            "definitionRequired": required, "definitionStatus": "defined" if definitions else "label-only",
            "definitionExcerpt": (definitions[0][:220] if definitions else ""),
        })

    if missing:
        print("MISSING terms:", missing)
        return 2

    subset.add((URIRef("urn:bev:v3:subset"), OWL.versionInfo, Literal("v3-subset-0.1")))
    subset.add((URIRef("urn:bev:v3:subset"), RDFS.comment, Literal(
        "V1.1 slice: definitions copied from pinned files; provenance annotations bev:derivedFromFile/sourceSha256. Not a full import closure.")))

    subset.serialize(destination=OUT / "subset_v3.ttl", format="turtle")
    graph_hash = hashlib.sha256("\n".join(sorted(
        line for line in to_canonical_graph(subset).serialize(format="nt").splitlines() if line.strip()
    )).encode()).hexdigest()

    (OUT / "onto_pins_v3.json").write_text(json.dumps(pins, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    manifest = {
        "subset": "v3/tbox/subset_v3.ttl",
        "triples": len(subset),
        "terms": len(pins["terms"]),
        "graphSha256": graph_hash,
        "termStatus": {t["prefLabel"]: t["definitionStatus"] for t in pins["terms"]},
        "outOfScope": {
            "knee": "no sourced class in pinned ontologies; D3-5 records knee_observed as a claim flag, not an ontology term",
            "referencePerformanceTest": "no sourced class; represented as BatteryCycling/BatteryTest + context fields, see V1.2",
            "stateOfHealth-ontology": "RQ3.2 closed (DEC-V3-005); SoH is a ratio defined in D3-1, not an estimate class",
        },
    }
    (OUT / "subset_v3_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"terms={len(pins['terms'])} triples={len(subset)} graph={graph_hash[:16]}")
    print(f"label-only: {[t['prefLabel'] for t in pins['terms'] if t['definitionStatus'] != 'defined']}")
    print(f"wrote {OUT / 'subset_v3.ttl'} and onto_pins_v3.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
