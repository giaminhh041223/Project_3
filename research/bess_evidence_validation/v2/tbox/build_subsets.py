"""Build pinned v2 TBox subsets (W1.1/W1.2), rev.6.

Fixes from W1.1/W1.2 review:
- copy blank-node closures (OWL restrictions, task ordering axioms);
- keep external class/property definitions that BTO itself defines;
- separate BTO-stack and BattINFO-stack import maps;
- record ancestors added from pins and unresolved ancestors accurately;
- resolve restriction references to a fixed point from pinned sources;
- add canonical graph hash for reproducibility.

These are profile subsets, not full OWL imports.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import rdflib

from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, SKOS, URIRef
from rdflib.namespace import DCTERMS, XSD
from rdflib.compare import to_canonical_graph

ROOT = Path(__file__).resolve().parents[2]
UP = ROOT / "v2" / "tbox" / "upstream"
OUT = ROOT / "v2" / "tbox"

BTO = Namespace("http://w3id.org/emmo-bto/bto#")
BTO_ONT = URIRef("http://w3id.org/emmo-bto/bto")
BDO = Namespace("https://w3id.org/emmo/domain/battery#")
PROFILE = URIRef("urn:bev:v2:tbox:battinfo-bdo-subset")
BTO_PROFILE = URIRef("urn:bev:v2:tbox:bto-subset")
PROV = Namespace("http://www.w3.org/ns/prov#")

BTO_IMPORT_MAP = {
    "https://w3id.org/emmo/domain/characterisation-methodology/chameo": "chameo_1.0.0.ttl",
    "https://w3id.org/emmo/1.0.2/reference/symbolic": "emmo_1.0.2.ttl",
    "https://w3id.org/emmo/domain/battery/battery": "bdo_0.18.6_battery.ttl",
    "https://w3id.org/emmo/domain/battery/reference/battery-quantities": "bdo_0.18.6_battery-quantities.ttl",
    "https://w3id.org/emmo/domain/battery/0.18.6/dependencies": "bdo_0.18.6_battery-dependencies.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry": "edo_0.31.1_electrochemistry.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/reference/electrochemistry-quantities": "edo_0.31.1_electrochemistry-quantities.ttl",
}

BATTINFO_IMPORT_MAP = {
    "https://w3id.org/emmo": "emmo_1.0.2.ttl",
    "https://w3id.org/battinfo/0.8.0/battinfo": "battinfo_5617393.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/battery": "bdo_0.21.0_battery.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/dependencies": "bdo_0.21.0_dependencies.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/reference/battery-quantities": "bdo_0.21.0_battery-quantities.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-cell-geometry": "bdo_0.21.0_modules/battery-cell-geometry.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-manufacturing": "bdo_0.21.0_modules/battery-manufacturing.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-testing": "bdo_0.21.0_modules/battery-testing.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/modules/battery-products": "bdo_0.21.0_modules/battery-products.ttl",
    "https://w3id.org/emmo/domain/battery/0.21.0/reference/battery-reference": "bdo_0.21.0_modules/battery-reference.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/electrochemistry": "edo_0.39.0_electrochemistry.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/dependencies": "edo_0.39.0_electrochemistry-dependencies.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/modules/electrochemistry-manufacturing": "edo_0.39.0_modules_electrochemistry-manufacturing.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/modules/electrochemistry-testing": "edo_0.39.0_modules_electrochemistry-testing.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/reference/electrochemistry-quantities": "edo_0.39.0_reference_electrochemistry-quantities.ttl",
    "https://w3id.org/emmo/domain/electrochemistry/0.39.0/reference/electrochemistry-reference": "edo_0.39.0_reference_electrochemistry-reference.ttl",
    "https://w3id.org/emmo/domain/chemical-substance/0.15.0/chemical-substance": "chemsub_0.15.0_chemical-substance.ttl",
}

# BDO 0.21 entity/test/quantity terms used by the v2 profile.
# SoC/SoH quantity classes are deliberately excluded (DEC-V2-001).
SEEDS = [
    "battery_74ed2670_657d_4f0b_b0a6_3f13bc2e9c17",  # Battery
    "battery_68ed592a_7924_45d0_a108_94d6275d57f0",  # BatteryCell
    "battery_9acfeea6_ca7f_4b97_9844_c38edf6387ec",  # BatteryModule
    "battery_be3b35a7_75a3_4be0_9265_beb178ea7b00",  # BatteryPack
    "battery_88b7849f_4c33_4206_a674_2489bf08d8b8",  # BatterySystem
    "battery_392b3f47_d62a_4bd4_a819_b58b09b8843a",  # PouchCell
    "battery_ac604ecd_cc60_4b98_b57c_74cd5d3ccd40",  # CylindricalBattery
    "battery_86c9ca80_de6f_417f_afdc_a7e52fa6322d",  # PrismaticBattery
    "battery_1cfbba6c_8824_4932_a23e_2141483acef7",  # BatteryCellSpecification
    "battery_142a444e_2575_41dd_8d69_52e438fc66d3",  # BatteryModuleSpecification
    "battery_c25c3fb4_14ce_4640_abcc_d4a6e641fee4",  # BatteryPackSpecification
    "battery_10702b58_1640_439a_8db6_ffda82beda70",  # BatterySystemSpecification
    "battery_a4ba7f50_5fe0_43f4_9862_4dd57e87a44c",  # BatterySpecification
    "battery_dca7729a_421a_4921_90cf_9692bb9eb081",  # BatteryTest
    "battery_1d33b96d_f362_41e5_b670_d33cd6a7ab28",  # BatteryCycling
    "battery_6c481323_498b_42c6_915a_53490f409430",  # BatteryMeasurement
    "battery_14ea92c1_2682_4c52_83a5_632adcfdb1ce",  # BatteryMeasurementResult
    "battery_2fbaf395_f3d4_4b86_8e8e_97a1fb6783f9",  # BatteryTestResult
    "battery_d9b99b14_44e8_473b_af8f_2a160429df69",  # BatteryTimeSeriesDataSet
    "battery_23e6170d_a70b_4de9_a4db_458e24a327ac",  # BatteryCycler
    "battery_bc033b97_a5b7_455c_94ce_e95676cb816b",  # BatteryCyclerSystem
    "battery_d07216b3_f8df_4905_8a6d_e8ec0abf0557",  # BatteryCellHolder
    "battery_230809da_bc18_42ec_ac94_4ca6a86292d1",  # BatteryQuantity
    "battery_87bb15ff_4fc2_4929_9938_0b31d9166001",  # BatteryEnergy
    "battery_fb9baf9b_680e_493e_a755_da9bb1fc9fae",  # NominalBatteryProperty
    "battery_5129704d_3e08_4bee_b2d3_7b9e193cb481",  # BatteryInterface
]

FORBIDDEN_LABELS = {"stateofcharge", "stateofhealth", "soc", "soh"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_graph_hash(g: Graph) -> str:
    canonical = to_canonical_graph(g)
    lines = sorted(line for line in canonical.serialize(format="nt").splitlines() if line.strip())
    return sha256_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def parse(path: Path) -> Graph:
    g = Graph()
    g.parse(path)
    return g


def copy_cbd(src: Graph, dst: Graph, node: BNode, seen: set[BNode]) -> None:
    if node in seen:
        return
    seen.add(node)
    for p, o in src.predicate_objects(node):
        dst.add((node, p, o))
        if isinstance(o, BNode):
            copy_cbd(src, dst, o, seen)


def copy_subject(src: Graph, dst: Graph, subject, seen_bnodes: set[BNode]) -> None:
    for p, o in src.predicate_objects(subject):
        dst.add((subject, p, o))
        if isinstance(o, BNode):
            copy_cbd(src, dst, o, seen_bnodes)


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


def resolve_restriction_refs(out: Graph, sources: list[Graph]) -> None:
    """Copy restriction dependencies until no new pinned definition is added."""
    seen_bnodes: set[BNode] = set()
    while True:
        before = len(out)
        for r in list(out.subjects(RDF.type, OWL.Restriction)):
            refs = []
            for pred in (OWL.onProperty, OWL.someValuesFrom, OWL.allValuesFrom, OWL.hasValue, OWL.onClass, OWL.onDataRange):
                refs.extend(out.objects(r, pred))
            for ref in refs:
                if not isinstance(ref, URIRef) or ref == XSD.string or any(out.predicate_objects(ref)):
                    continue
                for src in sources:
                    if any(src.predicate_objects(ref)):
                        copy_subject(src, out, ref, seen_bnodes)
                        break
        if len(out) == before:
            return


def copy_class_ancestors(out: Graph, sources: list[Graph]) -> tuple[set[str], set[str]]:
    """Copy class ancestors from pinned sources and report additions/gaps."""
    seen_bnodes: set[BNode] = set()
    added: set[str] = set()
    missing: set[str] = set()
    stack = [s for s in out.subjects(RDF.type, OWL.Class)]
    visited: set[URIRef] = set()
    while stack:
        cls = stack.pop()
        if not isinstance(cls, URIRef) or cls in visited:
            continue
        visited.add(cls)
        for parent in out.objects(cls, RDFS.subClassOf):
            if not isinstance(parent, URIRef):
                continue
            if any(out.predicate_objects(parent)):
                stack.append(parent)
                continue
            found = False
            for src in sources:
                if any(src.predicate_objects(parent)):
                    copy_subject(src, out, parent, seen_bnodes)
                    added.add(str(parent))
                    stack.append(parent)
                    found = True
                    break
            if not found:
                missing.add(str(parent))
    return added, missing


def bto_subset() -> tuple[Graph, dict]:
    src_path = UP / "bto_c4bcc825.ttl"
    src = parse(src_path)
    out = Graph()
    for prefix, ns in src.namespaces():
        out.bind(prefix, ns)

    selected = set()
    for s in set(src.subjects()):
        if isinstance(s, BNode):
            continue
        if str(s) == str(BTO_ONT) or str(s).startswith(str(BTO)):
            selected.add(s)
            continue
        types = set(src.objects(s, RDF.type))
        if types & {OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty}:
            selected.add(s)

    seen_bnodes: set[BNode] = set()
    for s in selected:
        copy_subject(src, out, s, seen_bnodes)
    resolve_restriction_refs(out, [parse(UP / "chameo_1.0.0.ttl")])

    # Do not assert legacy equivalence without a verified bridge. Preserve the
    # source assertion as seeAlso and record it in bridge_candidates.csv.
    legacy_ns = (
        "https://w3id.org/emmo/domain/battery/battery#",
        "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#",
    )
    demoted = []
    for subject, target in list(out.subject_objects(OWL.equivalentClass)):
        if str(target).startswith(legacy_ns):
            out.remove((subject, OWL.equivalentClass, target))
            out.add((subject, RDFS.seeAlso, target))
            demoted.append([str(subject), str(target)])
    demoted.sort()  # graph iteration order varies per run; keep the manifest byte-stable

    out.bind("prov", PROV)
    out.add((BTO_PROFILE, RDF.type, OWL.Ontology))
    out.add((BTO_PROFILE, RDFS.label, Literal("BEV-BESS v2 BTO profile subset")))
    out.add((BTO_PROFILE, PROV.wasDerivedFrom, BTO_ONT))
    out.add((BTO_PROFILE, DCTERMS.description, Literal(
        "BTO namespace + external definitions in the BTO file + blank-node closure; not a full import closure."
    )))
    for iri in BTO_IMPORT_MAP:
        out.add((BTO_PROFILE, OWL.imports, URIRef(iri)))

    out_path = OUT / "bto_subset.ttl"
    out.serialize(destination=out_path, format="turtle")
    classes = sorted(str(s) for s in out.subjects(RDF.type, OWL.Class))
    props = sorted(
        str(s)
        for s in set(out.subjects(RDF.type, OWL.ObjectProperty))
        | set(out.subjects(RDF.type, OWL.DatatypeProperty))
    )
    restrictions = list(out.subjects(RDF.type, OWL.Restriction))
    imports = sorted(str(o) for o in out.objects(BTO_ONT, OWL.imports))
    external_defs = sorted(
        str(s)
        for s in selected
        if not str(s).startswith(str(BTO)) and str(s) != str(BTO_ONT)
    )
    manifest = {
        "artifactId": "bto_subset",
        "rev": 4,
        "profile": str(BTO_PROFILE),
        "source": "v2/tbox/upstream/bto_c4bcc825.ttl",
        "sourceSha256": sha256_file(src_path),
        "output": "v2/tbox/bto_subset.ttl",
        "outputSha256": sha256_file(out_path),
        "graphSha256": canonical_graph_hash(out),
        "sourceTriples": len(src),
        "outputTriples": len(out),
        "classes": len(classes),
        "properties": len(props),
        "restrictions": len(restrictions),
        "restrictionSemantics": restriction_stats(out),
        "termSources": {
            "battery_testing": "v2/tbox/upstream/bdo_0.18.6_battery-testing.ttl",
            "battery_dependencies": "v2/tbox/upstream/bdo_0.18.6_battery-dependencies.ttl",
        },
        "bnodeSubjects": len({s for s in out.subjects() if isinstance(s, BNode)}),
        "imports": imports,
        "importMap": dict(BTO_IMPORT_MAP),
        "importAliases": {
            "https://w3id.org/emmo/1.0.2/reference/symbolic": "https://w3id.org/emmo (EMMO monolith pin)",
            "https://w3id.org/emmo/domain/electrochemistry/electrochemistry": "https://w3id.org/emmo/domain/electrochemistry (EDO 0.31.1 unversioned ontology IRI)",
        },
        "externalDefinitions": external_defs,
        "bridgeTerms": [x for x in external_defs if any(k in x for k in ('domain/battery/battery#', 'domain/electrochemistry/electrochemistry#', 'emmo#hasNext', 'emmo#hasInput', 'emmo#hasOutput'))],
        "bridgeCandidates": "v2/tbox/bridge_candidates.csv",
        "legacyEquivalenceDemoted": demoted,
        "importGaps": {
            "emmo_symbolic": "mapped to EMMO core file; symbolic module not separately pinned",
            "edo_quantities": "BTO stack uses EDO 0.31.1 quantities; not BattINFO 0.39",
            "bdo_root_terms": "bdo_0.18.6_battery.ttl is a root/header; BatteryMeasurement/TimeSeries terms live in battery-testing",
        },
        "rdflibVersion": rdflib.__version__,
        "pythonVersion": sys.version.split()[0],
        "selection": "BTO namespace + external class/property definitions in BTO file + blank-node closure; no transitive imports",
    }
    return out, manifest


def bdo_subset() -> tuple[Graph, dict]:
    sources = [
        "battinfo_5617393.ttl",
        "bdo_0.21.0_battery.ttl",
        "bdo_0.21.0_battery-quantities.ttl",
        "bdo_0.21.0_modules/battery-products.ttl",
        "bdo_0.21.0_modules/battery-testing.ttl",
        "bdo_0.21.0_modules/battery-reference.ttl",
        "bdo_0.21.0_modules/battery-cell-geometry.ttl",
        "bdo_0.21.0_modules/battery-manufacturing.ttl",
        "bdo_0.21.0_modules/battery-manufacturing-lithium-ion.ttl",
    ]
    src = Graph()
    for name in sources:
        src.parse(UP / name)

    out = Graph()
    for prefix, ns in src.namespaces():
        out.bind(prefix, ns)
    out.bind("bev", Namespace("urn:bev:v2:tbox:"))
    out.add((PROFILE, RDF.type, OWL.Ontology))
    out.add((PROFILE, RDFS.label, Literal("BEV-BESS v2 BattINFO/BDO profile subset")))
    out.add((PROFILE, DCTERMS.description, Literal(
        "Selected BDO 0.21 entity/test/quantity terms; SoC/SoH quantity classes excluded."
    )))
    for iri in BATTINFO_IMPORT_MAP:
        out.add((PROFILE, OWL.imports, URIRef(iri)))

    seeds = [BDO[x] for x in SEEDS]
    selected: set[URIRef] = set(seeds)
    ancestors_added: set[str] = set()
    parent_context: dict[str, list[str]] = {}
    seen_bnodes: set[BNode] = set()

    for seed in seeds:
        copy_subject(src, out, seed, seen_bnodes)
        parents = [p for p in src.objects(seed, RDFS.subClassOf) if isinstance(p, URIRef)]
        parent_context[str(seed)] = [str(p) for p in parents]
        for parent in parents:
            if any(src.predicate_objects(parent)):
                if parent not in selected:
                    selected.add(parent)
                    ancestors_added.add(str(parent))
                    copy_subject(src, out, parent, seen_bnodes)

    resolution_source_names = [
        "emmo_1.0.2.ttl",
        "edo_0.39.0_reference_electrochemistry-reference.ttl",
        "edo_0.39.0_reference_electrochemistry-quantities.ttl",
    ]
    resolution_sources = [src] + [parse(UP / name) for name in resolution_source_names]
    while True:
        before = len(out)
        added, missing_ancestors = copy_class_ancestors(out, resolution_sources)
        ancestors_added.update(added)
        resolve_restriction_refs(out, resolution_sources)
        if len(out) == before:
            break

    out_path = OUT / "battinfo_bdo_subset.ttl"
    out.serialize(destination=out_path, format="turtle")
    restrictions = list(out.subjects(RDF.type, OWL.Restriction))
    forbidden_hits = []
    for s in out.subjects(SKOS.prefLabel, None):
        if str(out.value(s, SKOS.prefLabel) or "").lower() in FORBIDDEN_LABELS:
            forbidden_hits.append(str(s))

    manifest = {
        "artifactId": "battinfo_bdo_subset",
        "rev": 6,
        "profile": str(PROFILE),
        "sources": sources,
        "sourceSha256": {name: sha256_file(UP / name) for name in sources},
        "resolutionSources": resolution_source_names,
        "resolutionSourceSha256": {name: sha256_file(UP / name) for name in resolution_source_names},
        "output": "v2/tbox/battinfo_bdo_subset.ttl",
        "outputSha256": sha256_file(out_path),
        "graphSha256": canonical_graph_hash(out),
        "sourceTriples": len(src),
        "outputTriples": len(out),
        "seedIris": [str(x) for x in seeds],
        "seedCount": len(seeds),
        "selectedTerms": len(selected),
        "classCount": len(list(out.subjects(RDF.type, OWL.Class))),
        "restrictions": len(restrictions),
        "restrictionSemantics": restriction_stats(out),
        "restrictionRefPolicy": {
            str(XSD.string): "W3C XML Schema built-in datatype; no local definition required"
        },
        "termSources": {
            "bdo_quantities": "v2/tbox/upstream/bdo_0.21.0_battery-quantities.ttl",
            "bdo_modules": "v2/tbox/upstream/bdo_0.21.0_modules/*.ttl",
        },
        "bnodeSubjects": len({s for s in out.subjects() if isinstance(s, BNode)}),
        "parentContext": parent_context,
        "ancestorsAddedFromPins": sorted(ancestors_added),
        "missingAncestors": sorted(missing_ancestors),
        "forbiddenLabelHits": sorted(set(forbidden_hits)),
        "importMap": BATTINFO_IMPORT_MAP,
        "missingImports": [
            "https://w3id.org/emmo/domain/chemical-substance/0.15.0/dependencies",
        ],
        "importGaps": {
            "chemsub_dependencies": "not pinned; documented in import_coverage.json",
            "version_aliases": "declared version gaps are recorded in import_coverage.json; map keys are checked against owl:versionIRI",
            "bdo_modules": "selected modules pinned and mapped; terms copied selectively",
        },
        "modelingNotes": {
            "BatterySystem": "subClassOf EMMO HolisticSystem, not Battery; W2 must not infer BatterySystem ⊂ Battery",
            "BatteryEnergy": "owl:deprecated in BDO 0.21; W1.3 must choose replacement/quantity mapping",
        },
        "scopeNote": "BDO entity/test/minimal quantity seeds plus class ancestors and restriction dependencies from pinned EDO 0.39/EMMO. Ancestor closure may include Electrolyte/Separator; electrode-specific engine use remains outside W1.2. Capacity/C-rate remain W1.3 mapping inputs.",
        "rdflibVersion": rdflib.__version__,
        "pythonVersion": sys.version.split()[0],
        "selection": "BDO entity/test/quantity seeds + class ancestors + blank-node/restriction dependency closure from pinned sources; no full import closure; SoC/SoH excluded from output",
    }
    return out, manifest


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    bto, bto_manifest = bto_subset()
    bdo, bdo_manifest = bdo_subset()
    (OUT / "bto_import_map.json").write_text(
        json.dumps(BTO_IMPORT_MAP, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (OUT / "battinfo_import_map.json").write_text(
        json.dumps(BATTINFO_IMPORT_MAP, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (OUT / "import_map.json").write_text(
        json.dumps({"bto": BTO_IMPORT_MAP, "battinfo": BATTINFO_IMPORT_MAP}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (OUT / "subset_manifest.json").write_text(
        json.dumps({"bto": bto_manifest, "battinfoBdo": bdo_manifest}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"btoTriples": len(bto), "bdoTriples": len(bdo)}, indent=2))


if __name__ == "__main__":
    main()
