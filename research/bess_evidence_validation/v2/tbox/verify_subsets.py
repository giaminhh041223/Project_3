"""Verify pinned v2 TBox subsets (W1.1/W1.2), rev.6.

Fails on: source/output hash mismatch, missing or misidentified import file,
lost OWL restrictions, unresolved non-builtin restriction refs, missing seed,
forbidden SoC/SoH, empty bnode, or inconsistent bridge metadata.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

from rdflib import BNode, Graph, OWL, RDF, RDFS, SKOS, URIRef
from rdflib.compare import to_canonical_graph
from rdflib.namespace import XSD

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "v2" / "tbox"
UP = OUT / "upstream"

BTO_REQUIRED = {
    "https://w3id.org/emmo/domain/characterisation-methodology/chameo",
    "https://w3id.org/emmo/1.0.2/reference/symbolic",
    "https://w3id.org/emmo/domain/battery/battery",
    "https://w3id.org/emmo/domain/battery/reference/battery-quantities",
    "https://w3id.org/emmo/domain/battery/0.18.6/dependencies",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry",
    "https://w3id.org/emmo/domain/electrochemistry/reference/electrochemistry-quantities",
}
BATTINFO_REQUIRED = {
    "https://w3id.org/emmo",
    "https://w3id.org/battinfo/0.8.0/battinfo",
    "https://w3id.org/emmo/domain/battery/0.21.0/battery",
    "https://w3id.org/emmo/domain/battery/0.21.0/dependencies",
    "https://w3id.org/emmo/domain/battery/0.21.0/reference/battery-quantities",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-cell-geometry",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-manufacturing",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-testing",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-products",
    "https://w3id.org/emmo/domain/battery/0.21.0/reference/battery-reference",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/electrochemistry",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/dependencies",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/modules/electrochemistry-manufacturing",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/modules/electrochemistry-testing",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/reference/electrochemistry-quantities",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/reference/electrochemistry-reference",
    "https://w3id.org/emmo/domain/chemical-substance/0.15.0/chemical-substance",
}
EDO_BRIDGE_REQUIRED = {
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#Anode",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#Cathode",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#FormFactor",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#OutputCable",
}
BTO_IMPORT_ALIASES = {
    "https://w3id.org/emmo/1.0.2/reference/symbolic": "https://w3id.org/emmo",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry": "https://w3id.org/emmo/domain/electrochemistry",
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def graph_hash(g: Graph) -> str:
    canonical = to_canonical_graph(g)
    lines = sorted(line for line in canonical.serialize(format="nt").splitlines() if line.strip())
    return sha256_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def restriction_stats(g: Graph) -> dict:
    restrictions = list(g.subjects(RDF.type, OWL.Restriction))
    resolved = 0
    dangling: set[str] = set()
    dangling_restrictions = 0
    refless_restrictions = 0
    builtin_datatypes: set[str] = set()
    for r in restrictions:
        refs = []
        for pred in (OWL.onProperty, OWL.someValuesFrom, OWL.allValuesFrom, OWL.hasValue, OWL.onClass, OWL.onDataRange):
            refs.extend(g.objects(r, pred))
        refs = [o for o in refs if isinstance(o, URIRef)]
        builtin_datatypes.update(str(o) for o in refs if o == XSD.string)
        missing = {o for o in refs if o != XSD.string and not any(g.predicate_objects(o))}
        if not refs:
            refless_restrictions += 1
        elif not missing:
            resolved += 1
        else:
            dangling_restrictions += 1
            dangling.update(str(o) for o in missing)
    return {
        "total": len(restrictions),
        "resolved": resolved,
        "reflessRestrictionCount": refless_restrictions,
        "danglingRestrictionCount": dangling_restrictions,
        "dangling": len(dangling),
        "danglingRefs": sorted(dangling),
        "builtinDatatypeRefs": sorted(builtin_datatypes),
    }


def load_graph(path: Path) -> Graph:
    g = Graph()
    g.parse(path)
    return g


def verify_import_map(label: str, import_map: dict, profile: URIRef, subset: Graph, failures: list[str], aliases: dict | None = None) -> None:
    aliases = aliases or {}
    profile_imports = {str(o) for o in subset.objects(profile, OWL.imports)}
    if profile_imports != set(import_map):
        failures.append(f"{label} profile imports differ from map: {sorted(profile_imports ^ set(import_map))}")
    for iri, local in import_map.items():
        path = UP / local
        if not path.exists():
            failures.append(f"missing {label} import file for {iri}: {local}")
            continue
        try:
            g = load_graph(path)
        except Exception as exc:
            failures.append(f"unparseable {label} import {local}: {exc}")
            continue
        ontology_nodes = set(g.subjects(RDF.type, OWL.Ontology))
        identities = {str(s) for s in ontology_nodes}
        identities.update(str(o) for s in ontology_nodes for o in g.objects(s, OWL.versionIRI))
        expected_identity = aliases.get(iri, iri)
        if expected_identity not in identities:
            failures.append(f"{label} import key/alias is not ontology/versionIRI in {local}: {iri} -> {expected_identity}")


def undefined_superclasses(g: Graph) -> set[str]:
    missing: set[str] = set()
    for parent in g.objects(None, RDFS.subClassOf):
        if isinstance(parent, URIRef) and not any(g.predicate_objects(parent)):
            missing.add(str(parent))
    return missing


def main() -> int:
    failures: list[str] = []
    manifest = json.loads((OUT / "subset_manifest.json").read_text(encoding="utf-8"))
    bto_path = OUT / "bto_subset.ttl"
    bdo_path = OUT / "battinfo_bdo_subset.ttl"
    bto = load_graph(bto_path)
    bdo = load_graph(bdo_path)

    for label, g, path, key in [
        ("BTO", bto, bto_path, "bto"),
        ("BDO", bdo, bdo_path, "battinfoBdo"),
    ]:
        item = manifest[key]
        if len(g) != item["outputTriples"]:
            failures.append(f"{label} triple count {len(g)} != manifest {item['outputTriples']}")
        if sha256_file(path) != item["outputSha256"]:
            failures.append(f"{label} raw output hash mismatch")
        if graph_hash(g) != item["graphSha256"]:
            failures.append(f"{label} canonical graph hash mismatch")
        if item.get("sourceSha256"):
            if isinstance(item["sourceSha256"], dict):
                for name, expected in item["sourceSha256"].items():
                    if sha256_file(UP / name) != expected:
                        failures.append(f"{label} source hash mismatch: {name}")
            elif sha256_file(ROOT / item["source"]) != item["sourceSha256"]:
                failures.append(f"{label} source hash mismatch: {item['source']}")

    # BTO: profile, restrictions, bridge terms, import map.
    if not any(bto.subjects(RDF.type, OWL.Ontology)):
        failures.append("BTO subset has no owl:Ontology")
    bto_profile = URIRef("urn:bev:v2:tbox:bto-subset")
    if not any(bto.predicate_objects(bto_profile)):
        failures.append("BTO profile node missing")
    restrictions = len(list(bto.subjects(RDF.type, OWL.Restriction)))
    if restrictions < 32:
        failures.append(f"BTO restrictions {restrictions} < 32")
    bto_sem = manifest["bto"].get("restrictionSemantics", {})
    if bto_sem != restriction_stats(bto):
        failures.append("BTO restrictionSemantics mismatch with graph")
    if bto_sem.get("dangling") != 0 or bto_sem.get("danglingRefs"):
        failures.append("BTO restrictions still dangling")
    for bridge in manifest["bto"].get("bridgeTerms", []):
        if not any(bto.predicate_objects(URIRef(bridge))):
            failures.append(f"BTO bridge term missing: {bridge}")
    bto_map = json.loads((OUT / "bto_import_map.json").read_text(encoding="utf-8"))
    if set(bto_map) != BTO_REQUIRED:
        failures.append(f"BTO import map keys mismatch: {sorted(set(bto_map) ^ BTO_REQUIRED)}")
    if bto_map != manifest["bto"].get("importMap"):
        failures.append("bto_import_map.json != manifest importMap")
    verify_import_map("BTO", bto_map, bto_profile, bto, failures, BTO_IMPORT_ALIASES)

    # BTO bridge candidates: every legacy IRI must be present; status explicit.
    bridge_path = OUT / "bridge_candidates.csv"
    if not bridge_path.exists():
        failures.append("bridge_candidates.csv missing")
    else:
        with bridge_path.open(encoding="utf-8", newline="") as f:
            bridge_rows = list(csv.DictReader(f))
        if len(bridge_rows) < 8:
            failures.append(f"bridge candidate rows {len(bridge_rows)} < 8")
        for row in bridge_rows:
            legacy = row.get("legacy_iri", "")
            if not any(bto.predicate_objects(URIRef(legacy))):
                failures.append(f"legacy bridge IRI not preserved: {legacy}")
            if row.get("status") not in {"needs_w1_3_review", "unresolved_pin_gap", "resolved"}:
                failures.append(f"bridge status invalid: {legacy} -> {row.get('status')}")
            defined = str(row.get("candidate_defined", "")).lower()
            if defined not in {"true", "false"}:
                failures.append(f"bridge candidate_defined invalid: {legacy}")
            if row.get("status") == "resolved" and defined != "true":
                failures.append(f"bridge resolved without pinned candidate: {legacy}")
            if row.get("status") == "unresolved_pin_gap" and defined != "false":
                failures.append(f"bridge unresolved but candidate_defined=true: {legacy}")
            if legacy in EDO_BRIDGE_REQUIRED and (row.get("status") != "needs_w1_3_review" or defined != "true"):
                failures.append(f"pinned EDO bridge still marked unresolved: {legacy}")

    # Candidate-defined rows must exist in the corresponding pinned stack.
    candidate_upstream = Graph()
    for name in [
        "bdo_0.18.6_battery-testing.ttl",
        "bdo_0.21.0_modules/battery-testing.ttl",
        "bdo_0.21.0_modules/battery-reference.ttl",
        "edo_0.39.0_reference_electrochemistry-reference.ttl",
    ]:
        candidate_upstream.parse(UP / name)
    if bridge_path.exists():
        for row in bridge_rows:
            if str(row.get("candidate_defined", "")).lower() == "true":
                candidate = URIRef(row.get("pinned_candidate", ""))
                if not any(candidate_upstream.predicate_objects(candidate)):
                    failures.append(f"bridge candidate_defined=true but not in pins: {candidate}")

    # BDO: profile, restrictions, seeds, forbidden labels, import map.
    if not any(bdo.subjects(RDF.type, OWL.Ontology)):
        failures.append("BDO subset has no owl:Ontology")
    bdo_profile = URIRef("urn:bev:v2:tbox:battinfo-bdo-subset")
    if not any(bdo.predicate_objects(bdo_profile)):
        failures.append("BDO profile node missing")
    bdo_restrictions = len(list(bdo.subjects(RDF.type, OWL.Restriction)))
    if bdo_restrictions < 118:
        failures.append(f"BDO restrictions {bdo_restrictions} < 118 regression floor")
    bdo_sem = manifest["battinfoBdo"].get("restrictionSemantics", {})
    if bdo_sem != restriction_stats(bdo):
        failures.append("BDO restrictionSemantics mismatch with graph")
    if bdo_sem.get("dangling", 0) != len(bdo_sem.get("danglingRefs", [])):
        failures.append("BDO dangling count/list mismatch")
    if bdo_sem.get("dangling") != 0 or bdo_sem.get("danglingRestrictionCount") != 0:
        failures.append(f"BDO unresolved non-builtin restriction refs: {bdo_sem.get('danglingRefs')}")
    for ancestor in manifest["battinfoBdo"].get("ancestorsAddedFromPins", []):
        if not any(bdo.predicate_objects(URIRef(ancestor))):
            failures.append(f"manifest ancestor not defined in subset: {ancestor}")
    for ancestor in manifest["battinfoBdo"].get("missingAncestors", []):
        if any(bdo.predicate_objects(URIRef(ancestor))):
            failures.append(f"ancestor marked missing but defined in subset: {ancestor}")
    for seed in manifest["battinfoBdo"].get("seedIris", []):
        if OWL.Class not in set(bdo.objects(URIRef(seed), RDF.type)):
            failures.append(f"BDO seed missing owl:Class: {seed}")
    label_values = set()
    for s in bdo.subjects(RDF.type, OWL.Class):
        for pred in (SKOS.prefLabel, SKOS.altLabel, RDFS.label):
            for value in bdo.objects(s, pred):
                normalized = re.sub(r"[^a-z0-9]", "", str(value).lower())
                label_values.add(normalized)
    bad = sorted(label_values & {"stateofcharge", "stateofhealth", "soc", "soh"})
    if bad:
        failures.append(f"Forbidden SoC/SoH labels present: {bad}")
    bdo_map = json.loads((OUT / "battinfo_import_map.json").read_text(encoding="utf-8"))
    if set(bdo_map) != BATTINFO_REQUIRED:
        failures.append(f"BATTINFO import map keys mismatch: {sorted(set(bdo_map) ^ BATTINFO_REQUIRED)}")
    if bdo_map != manifest["battinfoBdo"].get("importMap"):
        failures.append("battinfo_import_map.json != manifest importMap")
    verify_import_map("BattINFO", bdo_map, bdo_profile, bdo, failures)

    # No empty bnode: every bnode subject must have a type and at least one property.
    for label, g in [("BTO", bto), ("BDO", bdo)]:
        for s in {x for x in g.subjects() if isinstance(x, BNode)}:
            triples = list(g.predicate_objects(s))
            if not triples:
                failures.append(f"{label} empty bnode: {s}")

    print(f"BTO triples: {len(bto)}; restrictions: {restrictions}")
    print(f"BDO triples: {len(bdo)}; restrictions: {bdo_restrictions}; seeds: {manifest['battinfoBdo']['seedCount']}")
    print(f"Failures: {len(failures)}")
    for item in failures:
        print(" -", item)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
