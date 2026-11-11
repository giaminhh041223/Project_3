"""Build W1.3 mapping_v2.csv, rev.2.

Rules:
- only asserted subClassOf/subPropertyOf/equivalence edges from pinned subsets;
- alias rows record both edges and are labelled `alias_canonical`;
- stable mapping IDs from content hash;
- bridge rows distinguish pinned targets from semantic acceptance;
- review status/reviewer are preserved, except stale unresolved-target bridge reviews.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import rdflib
from rdflib import Graph, OWL, RDF, RDFS, SKOS, URIRef

ROOT = Path(__file__).resolve().parents[2]
TBOX = ROOT / "v2" / "tbox"
UP = TBOX / "upstream"
OUT = TBOX / "mapping_v2.csv"
REVIEW_OVERLAY = TBOX / "mapping_review.csv"

BTO_NS = "http://w3id.org/emmo-bto/bto#"
BDO_NS = "https://w3id.org/emmo/domain/battery#"
LEGACY = (
    "https://w3id.org/emmo/domain/battery/battery#",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#",
)
ELUCIDATION = URIRef("https://w3id.org/emmo#EMMO_967080e5_2f42_4eb2_a3a9_c58143e835f9")

TARGET_FILES = {
    "https://w3id.org/emmo#": ("v2/tbox/upstream/emmo_1.0.2.ttl", "1.0.2", "EMMO"),
    "https://w3id.org/emmo/domain/characterisation-methodology/chameo#": ("v2/tbox/upstream/chameo_1.0.0.ttl", "1.0.0", "CHAMEO"),
    "https://w3id.org/emmo/domain/battery#": ("v2/tbox/upstream/bdo_0.21.0_modules/battery-reference.ttl", "0.21.0", "BDO"),
}
BDO_FILES = [
    "v2/tbox/upstream/bdo_0.21.0_modules/battery-reference.ttl",
    "v2/tbox/upstream/bdo_0.21.0_modules/battery-testing.ttl",
    "v2/tbox/upstream/bdo_0.21.0_modules/battery-products.ttl",
]
RELATIONS = {
    RDFS.subClassOf: "subClassOf",
    OWL.equivalentClass: "equivalentClass",
    RDFS.subPropertyOf: "subPropertyOf",
    OWL.equivalentProperty: "equivalentProperty",
}
FIELDS = [
    "mapping_id", "source_iri", "source_label", "source_stack", "source_file",
    "relation", "target_iri", "target_label", "target_stack", "target_file",
    "target_version", "definition", "derivation", "test", "semantic_flag",
    "review_status", "reviewer", "review_notes", "notes",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def label(g: Graph, s: URIRef) -> str:
    for pred in (SKOS.prefLabel, RDFS.label):
        value = g.value(s, pred)
        if value:
            return str(value)
    text = str(s)
    for sep in ("#", "/"):
        if sep in text:
            text = text.rsplit(sep, 1)[-1]
    return text


def definition(g: Graph, s: URIRef) -> str:
    for pred in (SKOS.definition, RDFS.comment, ELUCIDATION, SKOS.note):
        value = g.value(s, pred)
        if value:
            return str(value)[:600]
    return ""


def load_bdo_targets() -> tuple[Graph, dict[str, str]]:
    g = Graph()
    locations: dict[str, str] = {}
    for name in BDO_FILES:
        part = Graph()
        part.parse(ROOT / name)
        g += part
        for s in part.subjects():
            if isinstance(s, URIRef):
                locations.setdefault(str(s), name)
    return g, locations


def target_meta(target: str, source_stack: str) -> tuple[str, str, str]:
    for ns, (path, version, stack) in TARGET_FILES.items():
        if target.startswith(ns):
            return path, version, stack
    return "", "", "unknown"


def stable_id(source: str, relation: str, target: str) -> str:
    raw = f"{source}|{relation}|{target}".encode("utf-8")
    return "M-" + hashlib.sha1(raw).hexdigest()[:10]


def read_existing_review() -> dict[str, dict]:
    if not OUT.exists():
        return {}
    rows = list(csv.DictReader(OUT.open(encoding="utf-8-sig", newline="")))
    return {r["mapping_id"]: r for r in rows if r.get("mapping_id")}


def main() -> None:
    bto = Graph(); bto.parse(TBOX / "bto_subset.ttl")
    bdo = Graph(); bdo.parse(TBOX / "battinfo_bdo_subset.ttl")
    bdo_targets, bdo_locations = load_bdo_targets()
    target_graphs = {
        "EMMO": Graph(),
        "CHAMEO": Graph(),
        "BDO": bdo_targets,
    }
    target_graphs["EMMO"].parse(UP / "emmo_1.0.2.ttl")
    target_graphs["CHAMEO"].parse(UP / "chameo_1.0.0.ttl")
    edo = Graph()
    edo.parse(UP / "edo_0.39.0_reference_electrochemistry-reference.ttl")

    crossexisting = read_existing_review()
    rows: list[dict] = []
    candidate_count = 0
    seen = set()

    def add(row: dict) -> None:
        nonlocal candidate_count
        key = (row["source_iri"], row["relation"], row["target_iri"])
        if key in seen:
            return
        seen.add(key)
        candidate_count += 1
        row["mapping_id"] = stable_id(*key)
        old = crossexisting.get(row["mapping_id"], {})
        row["review_status"] = old.get("review_status", row.get("review_status", "proposed"))
        row["reviewer"] = old.get("reviewer", "")
        row["review_notes"] = old.get("review_notes", "")
        if row.get("test") == "bridge_target_defined":
            row["review_status"] = "needs_review"
            row["reviewer"] = ""
            row["review_notes"] = "Pinned EDO 0.39 target is now defined; semantic bridge requires a new technical/IR review."
        rows.append(row)

    for source_stack, source_file, graph, source_ns in [
        ("BTO", "v2/tbox/bto_subset.ttl", bto, BTO_NS),
        ("BattINFO-BDO", "v2/tbox/battinfo_bdo_subset.ttl", bdo, BDO_NS),
    ]:
        # asserted relations
        for s in graph.subjects():
            if not isinstance(s, URIRef) or not str(s).startswith(source_ns):
                continue
            for pred, relation in RELATIONS.items():
                for o in graph.objects(s, pred):
                    if not isinstance(o, URIRef):
                        continue
                    target = str(o)
                    if target.startswith(LEGACY):
                        continue
                    path, version, stack = target_meta(target, source_stack)
                    if stack == "unknown":
                        continue
                    if stack == "BDO":
                        path = bdo_locations.get(target, path)
                    g = target_graphs[stack]
                    if not any(g.predicate_objects(o)):
                        continue
                    add({
                        "source_iri": str(s), "source_label": label(graph, s),
                        "source_stack": source_stack, "source_file": source_file,
                        "relation": relation, "target_iri": target,
                        "target_label": label(g, o), "target_stack": stack,
                        "target_file": path, "target_version": version,
                        "definition": definition(graph, s) or definition(g, o),
                        "derivation": "asserted", "test": "relation_asserted",
                        "semantic_flag": "",
                        "review_status": "proposed", "reviewer": "", "review_notes": "",
                        "notes": "",
                    })

    # BTO alias -> canonical EMMO: record both edges.
    emmo = target_graphs["EMMO"]
    alias_map = {}
    for alias in bto.subjects(RDF.type, OWL.Class):
        if not str(alias).startswith("https://w3id.org/emmo#"):
            continue
        for canonical in bto.objects(alias, OWL.equivalentClass):
            if isinstance(canonical, URIRef) and any(emmo.predicate_objects(canonical)):
                alias_map[alias] = canonical
    for s in bto.subjects(RDF.type, OWL.Class):
        if not str(s).startswith(BTO_NS):
            continue
        for alias in bto.objects(s, RDFS.subClassOf):
            if alias not in alias_map:
                continue
            canonical = alias_map[alias]
            add({
                "source_iri": str(s), "source_label": label(bto, s),
                "source_stack": "BTO", "source_file": "v2/tbox/bto_subset.ttl",
                "relation": "subClassOf", "target_iri": str(canonical),
                "target_label": label(emmo, canonical), "target_stack": "EMMO",
                "target_file": "v2/tbox/upstream/emmo_1.0.2.ttl",
                "target_version": "1.0.2",
                "definition": definition(bto, s) or definition(emmo, canonical),
                "derivation": f"alias_canonical:{alias}", "test": "alias_equivalence",
                "semantic_flag": "",
                "review_status": "proposed", "reviewer": "", "review_notes": "",
                "notes": "",
            })

    # BTO property alias -> canonical EMMO property.
    alias_props = {}
    for alias in bto.subjects(RDF.type, OWL.ObjectProperty):
        if not str(alias).startswith("https://w3id.org/emmo#"):
            continue
        for canonical in bto.objects(alias, OWL.equivalentProperty):
            if isinstance(canonical, URIRef) and any(emmo.predicate_objects(canonical)):
                alias_props[alias] = canonical
    for s in bto.subjects(RDF.type, OWL.ObjectProperty):
        if not str(s).startswith(BTO_NS):
            continue
        for alias in bto.objects(s, RDFS.subPropertyOf):
            if alias not in alias_props:
                continue
            canonical = alias_props[alias]
            add({
                "source_iri": str(s), "source_label": label(bto, s),
                "source_stack": "BTO", "source_file": "v2/tbox/bto_subset.ttl",
                "relation": "subPropertyOf", "target_iri": str(canonical),
                "target_label": label(emmo, canonical), "target_stack": "EMMO",
                "target_file": "v2/tbox/upstream/emmo_1.0.2.ttl",
                "target_version": "1.0.2",
                "definition": definition(bto, s) or definition(emmo, canonical),
                "derivation": f"alias_canonical:{alias}", "test": "alias_equivalence",
                "semantic_flag": "",
                "review_status": "proposed", "reviewer": "", "review_notes": "",
                "notes": "",
            })

    # Legacy EDO bridge rows: target resolution and semantic acceptance are separate.
    bridge_path = TBOX / "bridge_candidates.csv"
    if bridge_path.exists():
        for row in csv.DictReader(bridge_path.open(encoding="utf-8-sig", newline="")):
            if row.get("status") not in {"unresolved_pin_gap", "needs_w1_3_review"}:
                continue
            source = row["legacy_iri"]
            is_unresolved = row.get("status") == "unresolved_pin_gap"
            is_pinned_edo = (
                row.get("status") == "needs_w1_3_review"
                and row.get("candidate_defined", "").lower() == "true"
                and source.startswith("https://w3id.org/emmo/domain/electrochemistry/electrochemistry#")
            )
            if not is_unresolved and not is_pinned_edo:
                continue
            target = row["pinned_candidate"]
            target_node = URIRef(target)
            add({
                "source_iri": source, "source_label": label(bto, URIRef(source)),
                "source_stack": "BTO-legacy", "source_file": "v2/tbox/bto_subset.ttl",
                "relation": "deferred", "target_iri": target,
                "target_label": label(edo, target_node) if is_pinned_edo else target.rsplit("#", 1)[-1],
                "target_stack": "EDO" if is_pinned_edo else "EDO-unpinned",
                "target_file": "v2/tbox/upstream/edo_0.39.0_reference_electrochemistry-reference.ttl" if is_pinned_edo else "unpinned",
                "target_version": "0.39.0" if is_pinned_edo else "0.31.1/0.39",
                "definition": definition(bto, URIRef(source)) or (definition(edo, target_node) if is_pinned_edo else ""),
                "derivation": "bridge_candidate",
                "test": "bridge_target_defined" if is_pinned_edo else "deferred_unpinned_target",
                "semantic_flag": "bridge_unverified;derived_source_label" if is_pinned_edo else "unpinned_target",
                "review_status": "needs_review" if is_pinned_edo else "deferred",
                "reviewer": "", "review_notes": "",
                "notes": row.get("note", "") + "; source_label derived from legacy IRI",
            })

    # Explicitly exclude deprecated BatteryEnergy from exact mapping.
    rows = [r for r in rows if r["source_iri"] != "https://w3id.org/emmo/domain/battery#battery_87bb15ff_4fc2_4929_9938_0b31d9166001"]
    if not 30 <= len(rows) <= 50:
        raise SystemExit(f"mapping rows {len(rows)} outside 30-50 (candidate {candidate_count})")

    # Semantic flags for known upstream category issues.
    for r in rows:
        if r["source_label"] in {"BatteryTestResult", "VoltageSource", "BatteryTimeSeriesDataSet"} and not r["semantic_flag"]:
            r["semantic_flag"] = "upstream_category_review"
    sources = Counter(r["source_iri"] for r in rows)
    for r in rows:
        if sources[r["source_iri"]] > 1 and r["relation"] != "deferred":
            r["semantic_flag"] = (r["semantic_flag"] + ";multiple_superclass").strip(";")

    rows.sort(key=lambda r: (r["source_stack"], r["source_label"], r["target_stack"], r["target_label"], r["mapping_id"]))
    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)

    digest = sha256(OUT)
    mapped_bridge_sources = {r["source_iri"] for r in rows if r["derivation"] == "bridge_candidate"}
    manifest = {
        "mappingVersion": "2.2.0",
        "candidateCount": candidate_count,
        "rowCount": len(rows),
        "bySourceStack": dict(Counter(r["source_stack"] for r in rows)),
        "byTargetStack": dict(Counter(r["target_stack"] for r in rows)),
        "deferredCount": sum(1 for r in rows if r["review_status"] == "deferred"),
        "mappingCsv": "v2/tbox/mapping_v2.csv",
        "mappingSha256": digest,
        "inputSha256": {
            "bto_subset": sha256(TBOX / "bto_subset.ttl"),
            "battinfo_bdo_subset": sha256(TBOX / "battinfo_bdo_subset.ttl"),
            "emmo": sha256(UP / "emmo_1.0.2.ttl"),
            "chameo": sha256(UP / "chameo_1.0.0.ttl"),
            "edo_reference": sha256(UP / "edo_0.39.0_reference_electrochemistry-reference.ttl"),
            "bdo_reference": sha256(UP / "bdo_0.21.0_modules/battery-reference.ttl"),
            "bdo_testing": sha256(UP / "bdo_0.21.0_modules/battery-testing.ttl"),
            "bdo_products": sha256(UP / "bdo_0.21.0_modules/battery-products.ttl"),
            "bridge_candidates": sha256(TBOX / "bridge_candidates.csv"),
        },
        "buildScriptSha256": sha256(Path(__file__)),
        "rdflibVersion": rdflib.__version__,
        "pythonVersion": sys.version.split()[0],
        "unmappedBridgeCandidates": [
            {"source": r["legacy_iri"], "candidate": r["pinned_candidate"], "status": r["status"]}
            for r in csv.DictReader(bridge_path.open(encoding="utf-8-sig", newline=""))
            if r.get("status") == "needs_w1_3_review"
            and not r["legacy_iri"].endswith("#Fixture")
            and r["legacy_iri"] not in mapped_bridge_sources
        ],
        "excludedFromMapping": ["BatteryEnergy (owl:deprecated)"],
        "gaps": [
            "Four EDO 0.39 bridge targets are pinned and defined, but semantic equivalence remains needs_review; no electrode-specific engine use",
            "BatteryEnergy excluded because owl:deprecated; replacement TBD",
            "QUDT quantity/unit terms not in exact-inheritance mapping; W1.5/W3",
        ],
        "selection": "asserted + alias + pinned/deferred bridge rows; BatteryEnergy explicitly excluded; 3 BDO bridge candidates listed separately; deterministic sort; no silent truncation",
        "reviewStatus": dict(Counter(r["review_status"] for r in rows)),
    }
    (TBOX / "mapping_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT} with {len(rows)} rows (candidate {candidate_count})")


if __name__ == "__main__":
    main()
