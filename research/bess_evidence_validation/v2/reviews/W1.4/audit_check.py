"""W1.4 independent audit of v2/tbox/mapping_v2.csv (AI-assisted technical audit).

Re-implements the row evidence tests without importing verify_mapping.py, adds
label/definition/type cross-checks, and measures subset coverage that W1.3 does not
assert. Row decisions live in VERDICTS; a row is accepted only when its mechanical
checks pass and no category-error rule fires. Writes audit_findings.json.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

from rdflib import Graph, OWL, RDF, RDFS, URIRef

ROOT = Path(__file__).resolve().parents[3]
TBOX = ROOT / "v2" / "tbox"
UP = TBOX / "upstream"
PREF = URIRef("http://www.w3.org/2004/02/skos/core#prefLabel")
DEFO = URIRef("https://w3id.org/emmo#EMMO_967080e5_2f42_4eb2_a3a9_c58143e835f9")

SOURCE_FILES = {
    "BTO": ("v2/tbox/bto_subset.ttl", "http://w3id.org/emmo-bto/bto#"),
    "BTO-legacy": ("v2/tbox/bto_subset.ttl", "http://w3id.org/emmo-bto/bto#"),
    "BattINFO-BDO": ("v2/tbox/battinfo_bdo_subset.ttl", "https://w3id.org/emmo/domain/battery#battery_"),
}
PINNED = {
    "EMMO": ["v2/tbox/upstream/emmo_1.0.2.ttl"],
    "CHAMEO": ["v2/tbox/upstream/chameo_1.0.0.ttl"],
    "BDO": [
        "v2/tbox/upstream/bdo_0.21.0_modules/battery-reference.ttl",
        "v2/tbox/upstream/bdo_0.21.0_modules/battery-testing.ttl",
        "v2/tbox/upstream/bdo_0.21.0_modules/battery-products.ttl",
    ],
}
ALL_UPSTREAM = sorted(str(p.relative_to(ROOT)) for p in UP.rglob("*.ttl"))
LEGACY_PREFIXES = (
    "https://w3id.org/emmo/domain/battery/battery#",
    "https://w3id.org/emmo/domain/electrochemistry/electrochemistry#",
)
CLASSES = {str(OWL.Class), str(OWL.Restriction)}
PROPS = {str(OWL.ObjectProperty), str(OWL.DatatypeProperty), str(OWL.AnnotationProperty), str(RDF.Property)}
BRIDGE_REASONS = {
    "EDO-pin-stub": "candidate IRI is defined in no local upstream file; pinned EDO 0.39.0 module is a 28-triple import stub",
    "seeAlso-only": "subset evidence is rdfs:seeAlso, not an OWL inheritance edge",
}

ALIAS_NOTE = (
    "Alias chain verified in subset (source -> label-IRI, label-IRI owl:equivalent* -> canonical IRI). "
    "Validity depends on EMMO 1.0.2 keeping the label alias; file pinned by sha256."
)
VERDICTS = {
    "M-e818b1cd43": (
        "needs_review",
        "BTO really asserts VoltageSource subClassOf CHAMEO ReferenceSample, but ReferenceSample is the ISO "
        "material-reference-sample class while the BTO comment describes a calibration instrument: category "
        "mismatch. Inherited-only until A1 decides (keep with do-not-infer restriction, or retarget to "
        "CharacterisationMeasurementInstrument). Not accepted, so v2 rules must not lean on it.",
    ),
    "M-2a40d70da8": (
        "rejected",
        "Evidence is rdfs:seeAlso only (owl:equivalentClass demoted by W1.1) and the target is an unpinned legacy "
        "EDO IRI, while BTO Fixture subClassOf BatteryHolder already gives a pinned path through M-f87e21daf1 "
        "(CHAMEO Holder). A2: remove the bridge row, keep seeAlso as an annotation only.",
    ),
    "M-b748179444": ("needs_review", BRIDGE_REASONS["EDO-pin-stub"] + ". A3: pin full EDO terms or drop Anode from v2."),
    "M-c43b507519": ("needs_review", BRIDGE_REASONS["EDO-pin-stub"] + ". A3: pin full EDO terms or drop Cathode from v2."),
    "M-1a4f8bb94b": (
        "needs_review",
        BRIDGE_REASONS["EDO-pin-stub"] + "; legacy FormFactor is also the rdfs:range of BTO hasCellForm. "
        "A3: pin EDO FormFactor or treat form factor as a BEV-authored attribute.",
    ),
    "M-3a38f80779": (
        "needs_review",
        BRIDGE_REASONS["EDO-pin-stub"] + "; legacy subject carries only owl:Class + seeAlso in the subset. "
        "A3: pin EDO OutputCable or close the term out of v2 scope.",
    ),
    "M-636569a11d": (
        "accepted",
        "BDO 0.21 asserts BatteryTestResult subClassOf EMMO Objective, and EMMO itself places MeasurementResult "
        "under Objective, so the edge is weak but true rather than a category error. Do not use it to infer "
        "result-ness: the informative v2 edge is M-c43c6fafef (BatteryMeasurementResult -> MeasurementResult).",
    ),
    "M-13e2a9bff7": (
        "accepted",
        "Dual superclass with M-ab9911026c is legal: the pinned EMMO 1.0.2 snapshot has neither a subclass nor a "
        "disjointness axiom between Dataset and DigitalData.",
    ),
    "M-ab9911026c": (
        "accepted",
        "Second asserted parent of BatteryTimeSeriesDataSet; no OWL conflict found in the pinned snapshot (see M-13e2a9bff7).",
    ),
}
for _alias_id in (
    "M-6b7a26abf9", "M-00b9641f0f", "M-96887a4f73", "M-29605f558d", "M-04dadc3f0c",
    "M-bc03591b9b", "M-adea0188ba", "M-23fcd39a55", "M-576c1c1124",
):
    VERDICTS.setdefault(_alias_id, ("accepted", ALIAS_NOTE))


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip().lower()


def labels(graph: Graph, iri: URIRef) -> list[str]:
    out = []
    for pred in (PREF, RDFS.label, DEFO):
        out += [str(o) for o in graph.objects(iri, pred) if isinstance(o, str)]
    return out


def comments(graph: Graph, iri: URIRef) -> list[str]:
    return [str(o) for p in (RDFS.comment, DEFO) for o in graph.objects(iri, p) if isinstance(o, str)]


def kinds(graph: Graph, iri: URIRef) -> set[str]:
    return {str(o) for o in graph.objects(iri, RDF.type)}


def defined_anywhere(iri: str, graphs: dict[str, Graph]) -> list[str]:
    u = URIRef(iri)
    return [name for name, g in graphs.items() if any(g.objects(u, RDF.type))]


def main() -> int:
    rows = list(csv.DictReader((TBOX / "mapping_v2.csv").open(encoding="utf-8-sig", newline="")))
    src_graphs, src_namespace = {}, {}
    for stack, (rel, ns) in SOURCE_FILES.items():
        graph = Graph()
        graph.parse(ROOT / rel)
        src_graphs[stack] = graph
        src_namespace[stack] = ns
    pin_graphs = {}
    for stack, rels in PINNED.items():
        graph = Graph()
        for rel in rels:
            graph.parse(ROOT / rel)
        pin_graphs[stack] = graph
    all_up = {}
    for rel in ALL_UPSTREAM:
        graph = Graph()
        try:
            graph.parse(ROOT / rel)
        except Exception:
            continue
        all_up[Path(rel).name] = graph

    mapped_sources = {r["source_iri"] for r in rows}
    mapped_pairs = {(r["source_iri"], r["target_iri"]) for r in rows}
    alias_edges = {
        (r["source_iri"], r["derivation"].split(":", 1)[1]) for r in rows if r["derivation"].startswith("alias_canonical:")
    }

    findings = []
    for row in rows:
        rid = row["mapping_id"]
        src = src_graphs[row["source_stack"]]
        s, t = URIRef(row["source_iri"]), URIRef(row["target_iri"])
        issues, notes = [], []
        derivation = row["derivation"]

        edge_ok = False
        if derivation == "asserted":
            pred = RDFS.subClassOf if row["relation"] == "subClassOf" else RDFS.subPropertyOf
            edge_ok = (s, pred, t) in src
            if not edge_ok:
                issues.append("asserted edge missing in subset")
        elif derivation.startswith("alias_canonical:"):
            alias = URIRef(derivation.split(":", 1)[1])
            pred = RDFS.subClassOf if row["relation"] == "subClassOf" else RDFS.subPropertyOf
            equiv = OWL.equivalentClass if row["relation"] == "subClassOf" else OWL.equivalentProperty
            edge_ok = (s, pred, alias) in src and (alias, equiv, t) in src
            if not edge_ok:
                issues.append("alias chain missing in subset")
            if alias == t:
                issues.append("alias IRI equals target IRI")
        elif derivation == "bridge_candidate":
            edge_ok = True
            if row["target_file"] != "unpinned":
                issues.append("bridge target_file not unpinned")
            if defined_anywhere(row["target_iri"], all_up):
                notes.append(
                    "bridge target exists only as a local declaration in "
                    + ",".join(defined_anywhere(row["target_iri"], all_up))
                    + ", not in a pinned target-stack module"
                )
        else:
            issues.append(f"unknown derivation {derivation}")

        if not any(src.objects(s, RDF.type)):
            issues.append("source undefined in subset")
        if row["source_label"] not in labels(src, s):
            issues.append(f"source_label not in subset labels {labels(src, s)}")

        if derivation != "bridge_candidate":
            pg = pin_graphs.get(row["target_stack"])
            if pg is None:
                issues.append("unknown target stack")
                pg = Graph()
            if not any(pg.objects(t, RDF.type)):
                issues.append("target undefined in pinned stack")
            else:
                sk, tk = kinds(src, s), kinds(pg, t)
                if row["relation"] == "subClassOf" and not (sk & CLASSES and tk & CLASSES):
                    issues.append(f"subClassOf kind mismatch {sorted(sk)} / {sorted(tk)}")
                if row["relation"] == "subPropertyOf" and not (sk & PROPS and tk & PROPS):
                    issues.append(f"subPropertyOf kind mismatch {sorted(sk)} / {sorted(tk)}")
                if row["target_label"] not in labels(pg, t):
                    issues.append(f"target_label not in pinned labels {labels(pg, t)}")
                definition = norm(row["definition"])
                target_blob = " | ".join(norm(c) for c in comments(pg, t))
                source_blob = " | ".join(norm(c) for c in comments(src, s))
                if not definition:
                    issues.append("empty definition")
                elif definition in target_blob:
                    notes.append("definition equals target comment")
                elif definition in source_blob:
                    notes.append("definition column holds the SOURCE comment, not the target definition")
                else:
                    issues.append("definition matches neither target nor source comment")
            if str(t).startswith(LEGACY_PREFIXES):
                issues.append("legacy-namespace target on a pinned row")
        elif str(t).startswith(LEGACY_PREFIXES):
            notes.append("legacy-namespace target IRI (unpinned)")

        if any(v == t for v in src.objects(s, RDFS.seeAlso)):
            notes.append("subset also carries rdfs:seeAlso toward this target")

        decision, note = VERDICTS.get(rid, ("accepted", ""))
        if issues and decision == "accepted":
            decision, note = "needs_review", "Mechanical check failed: " + "; ".join(issues)
        findings.append(
            {
                "mapping_id": rid,
                "source_label": row["source_label"],
                "source_stack": row["source_stack"],
                "target_label": row["target_label"],
                "relation": row["relation"],
                "derivation": derivation,
                "semantic_flag": row["semantic_flag"],
                "review_status_before": row["review_status"],
                "edge_ok": edge_ok,
                "issues": issues,
                "notes": notes,
                "reviewer_decision": decision,
                "decision_note": note,
            }
        )

    # ---- coverage: external edges of in-scope terms with no mapping row ----------
    gaps = []
    for stack in ("BTO", "BattINFO-BDO"):
        rel, ns = SOURCE_FILES[stack]
        graph = src_graphs[stack]
        subjects = {
            s
            for typ in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty)
            for s in graph.subjects(RDF.type, typ)
            if isinstance(s, URIRef)
        }
        for s, p, o in graph.triples((None, None, None)):
            if not (isinstance(s, URIRef) and isinstance(o, URIRef)) or s not in subjects:
                continue
            if p not in (RDFS.subClassOf, RDFS.subPropertyOf, OWL.equivalentClass, OWL.equivalentProperty, RDFS.range):
                continue
            in_scope = str(s).startswith(ns)
            legacy_subject = any(str(s).startswith(pre) for pre in LEGACY_PREFIXES)
            if not (in_scope or legacy_subject):
                continue  # imported EMMO/CHAMEO/BDO internal edges, not this profile's obligations
            if str(o).startswith((ns, "http://w3id.org/emmo-bto/bto#")) or str(o) == str(s):
                continue
            if str(o).startswith("urn:") or o == URIRef("http://w3id.org/emmo-bto/bto#BatteryTestingOntology"):
                continue
            stack_hit = next((name for name, pg in pin_graphs.items() if any(pg.objects(o, RDF.type))), None)
            if stack_hit and (str(s), str(o)) in mapped_pairs:
                continue
            if (str(s), str(o)) in alias_edges:
                continue  # source -> EMMO label-alias edge consumed by an alias_canonical row
            if stack_hit and p in (OWL.equivalentClass, OWL.equivalentProperty) and str(s) in mapped_sources:
                continue  # consumed as the alias evidence of an alias_canonical row
            deprecated = any(str(v).lower() == "true" for v in graph.objects(s, OWL.deprecated))
            if deprecated:
                bucket = "deprecated_excluded"
            elif p == RDFS.range:
                bucket = "range_reference_unmapped"
            elif legacy_subject:
                bucket = "legacy_subject_edge_without_row"
            elif stack_hit:
                bucket = "missing_row_pinned_target"
            else:
                bucket = "missing_row_unresolvable_target"
            gaps.append(
                {
                    "bucket": bucket,
                    "stack": stack,
                    "source": str(s),
                    "source_label": next(iter(labels(graph, s)), ""),
                    "predicate": str(p).split("#")[-1].split("/")[-1],
                    "target": str(o),
                    "target_label": next(iter(labels(pin_graphs[stack_hit], o)), "") if stack_hit else "",
                    "target_stack": stack_hit or "undefined-in-local-pins",
                    "defined_in_local_upstream": defined_anywhere(str(o), all_up),
                }
            )
    seen, dedup = set(), []
    for g in sorted(gaps, key=lambda x: (x["bucket"], x["stack"], x["source_label"], x["target_label"])):
        key = (g["source"], g["predicate"], g["target"])
        if key not in seen:
            seen.add(key)
            dedup.append(g)
    gaps = dedup

    # ---- coverage: in-scope terms reachable through a mapping row ----------------
    term_stats = {}
    for stack in ("BTO", "BattINFO-BDO"):
        rel, ns = SOURCE_FILES[stack]
        graph = src_graphs[stack]
        terms = {
            s
            for typ in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty)
            for s in graph.subjects(RDF.type, typ)
            if isinstance(s, URIRef) and str(s).startswith(ns)
        }
        direct = {s for s in terms if str(s) in mapped_sources}
        reachable = set(direct)
        for s in terms - direct:
            node, depth = s, 0
            while depth < 8:
                parents = [
                    p
                    for pred in (RDFS.subClassOf, RDFS.subPropertyOf)
                    for p in graph.objects(node, pred)
                    if isinstance(p, URIRef) and str(p).startswith(ns)
                ]
                if not parents:
                    break
                node, depth = parents[0], depth + 1
                if str(node) in mapped_sources:
                    reachable.add(s)
                    break
        legacy = {
            s
            for typ in (OWL.Class, OWL.ObjectProperty)
            for s in graph.subjects(RDF.type, typ)
            if isinstance(s, URIRef) and any(str(s).startswith(pre) for pre in LEGACY_PREFIXES)
        }
        term_stats[stack] = {
            "in_scope_terms": len(terms),
            "rows_source_direct": len(direct),
            "reachable_via_in_scope_parent": len(reachable),
            "no_pinned_path": len(terms) - len(reachable),
            "legacy_namespace_terms_present": len(legacy),
            "legacy_terms_with_own_row": len({s for s in legacy if str(s) in mapped_sources}),
            "no_pinned_path_examples": sorted(next(iter(labels(graph, s)), str(s)) for s in terms - reachable)[:14],
        }

    counts = {
        "rows": len(rows),
        "by_derivation": dict(Counter(f["derivation"].split(":")[0] for f in findings)),
        "mandatory_scope": {
            "alias_rows": sum(1 for f in findings if f["derivation"].startswith("alias")),
            "bridge_rows": sum(1 for f in findings if f["derivation"] == "bridge_candidate"),
            "upstream_category_flag_rows": sum(1 for f in findings if "upstream_category" in f["semantic_flag"]),
            "audited_rows": len(findings),
        },
        "decisions": dict(Counter(f["reviewer_decision"] for f in findings)),
        "rows_with_mechanical_issues": sum(1 for f in findings if f["issues"]),
        "issue_counter": dict(Counter(i for f in findings for i in f["issues"])),
        "coverage_gaps": len(gaps),
        "coverage_buckets": dict(Counter(g["bucket"] for g in gaps)),
        "term_stats": term_stats,
    }
    (Path(__file__).resolve().parent / "audit_findings.json").write_text(
        json.dumps({"counts": counts, "rows": findings, "coverage_gaps": gaps}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(json.dumps(counts, indent=2))
    for f in findings:
        if f["issues"] or f["reviewer_decision"] != "accepted":
            print(
                f"{f['reviewer_decision']:>12} {f['mapping_id']} {f['source_label']} -> {f['target_label']}: "
                + ("ISSUES " + "; ".join(f["issues"]) + " | " if f["issues"] else "")
                + f["decision_note"][:150]
            )
    for g in gaps:
        print(
            f"GAP [{g['bucket']}] {g['stack']} {g['source_label']} -{g['predicate']}-> "
            f"{g['target_label'] or g['target'][-42:]} ({g['target_stack']}) defined_in={g['defined_in_local_upstream']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
