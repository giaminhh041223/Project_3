"""Audit W1.2 rev.5 import coverage against the owl:imports declared upstream.

``verify_subsets.py`` compares the import map with a hard-coded key set, so a
module upstream imports but the map omits can never fail.  This script derives
the requirement from the pinned files and classifies every declared import:

- ``mapped``          exact key in the stack's import map;
- ``alias_exact``     no exact key, but a pinned file declares the imported IRI
                      as its ontology IRI/owl:versionIRI, or declares a matching
                      versioned/unversioned alias (w3id serves both forms);
- ``alias_version``   same base IRI, but the only pinned file is another
                      version (a real provenance gap, listed for V1);
- ``absent``          no pinned file: the module must carry a reason in
                      ``import_coverage.json``.

``--write`` rewrites ``import_coverage.json`` (keeping hand-written
``absentPolicy``); ``verify_imports.py`` re-runs the same logic and fails when
coverage and pinned files disagree.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

from rdflib import Graph, OWL, URIRef
from rdflib.namespace import XSD

ROOT = Path(__file__).resolve().parents[2]
TBOX = ROOT / "v2" / "tbox"
UP = TBOX / "upstream"
SUBSET = TBOX / "battinfo_bdo_subset.ttl"
MAPS = {"bto": TBOX / "bto_import_map.json", "battinfo": TBOX / "battinfo_import_map.json"}
VERSION_SEG = re.compile(r"^\d+\.\d+\.\d+(?:-[A-Za-z0-9.]+)?$")
RANK = {"mapped": 0, "mapped_other_stack": 1, "alias_exact": 2, "alias_version": 3, "absent": 4}


def normalize(iri: str) -> str:
    return "/".join(seg for seg in iri.split("/") if not VERSION_SEG.match(seg))


def versions(iri: str) -> list[str]:
    return [seg for seg in iri.split("/") if VERSION_SEG.match(seg)]


def ns_of(iri: str) -> str:
    cut = max(iri.rfind("#"), iri.rfind("/"))
    return iri[: cut + 1] if cut >= 0 else iri


def stack_of(rel: str) -> str:
    return "bto" if rel.startswith("bto_") else "battinfo"


def load() -> tuple[dict, list[tuple[str, str]], dict[str, list[str]]]:
    maps = {k: json.loads(p.read_text(encoding="utf-8")) for k, p in MAPS.items()}
    onto: list[tuple[str, str]] = []
    imports_by_file: dict[str, list[str]] = {}
    for path in sorted(UP.rglob("*.ttl")):
        g = Graph()
        g.parse(path)
        rel = str(path.relative_to(UP)).replace("\\", "/")
        for s in g.subjects(None, OWL.Ontology):
            onto.append((str(s), rel))
            onto.extend((str(o), rel) for o in g.objects(s, OWL.versionIRI))
        imps = sorted({str(o) for o in g.objects(None, OWL.imports)})
        if imps:
            imports_by_file[rel] = imps
    return maps, onto, imports_by_file


def resolve(iri: str, maps: dict, stack: str, onto: list[tuple[str, str]]) -> tuple[str, str, str]:
    if iri in maps[stack]:
        return "mapped", maps[stack][iri], ""
    other = "bto" if stack == "battinfo" else "battinfo"
    if iri in maps[other]:
        return "mapped_other_stack", maps[other][iri], ""
    exact_identity = sorted({f for declared, f in onto if declared == iri})
    if exact_identity:
        return "alias_exact", exact_identity[0], ""
    base = normalize(iri)
    want = versions(iri)
    cands = sorted({f for declared, f in onto if normalize(declared) == base})
    exact = [f for f in cands if all(v in f for v in want)]
    if exact:
        return "alias_exact", sorted(exact)[0], ""
    if cands:
        return "alias_version", sorted(cands)[0], ",".join(want)
    return "absent", "", ""


def collect() -> tuple[list[dict], dict[str, dict]]:
    maps, onto, imports_by_file = load()
    rows: list[dict] = []
    for rel, imps in sorted(imports_by_file.items()):
        stack = stack_of(rel)
        for iri in imps:
            status, file, note = resolve(iri, maps, stack, onto)
            rows.append({"importer": rel, "stack": stack, "iri": iri, "status": status, "file": file, "note": note})
    best: dict[str, dict] = {}
    for r in rows:
        cur = best.get(r["iri"])
        if cur is None or RANK[r["status"]] < RANK[cur["status"]]:
            best[r["iri"]] = r
    return rows, best


def dangling(subset: Path) -> dict:
    if not subset.exists():
        return {"total": 0, "byKind": {}}
    g = Graph()
    g.parse(subset)
    refs: set[str] = set()
    for r in g.subjects(None, OWL.Restriction):
        for pred in (OWL.onProperty, OWL.someValuesFrom, OWL.allValuesFrom, OWL.hasValue, OWL.onClass, OWL.onDataRange):
            for o in g.objects(r, pred):
                if isinstance(o, URIRef) and o != XSD.string and not any(g.predicate_objects(o)):
                    refs.add(str(o))
    kinds = Counter(
        "datatype" if d.startswith("http://www.w3.org/2001/XMLSchema#")
        else "emmo-core" if d.startswith("https://w3id.org/emmo#")
        else "emmo-domain" if "w3id.org/emmo/domain" in d
        else "other"
        for d in refs
    )
    return {"total": len(refs), "byKind": dict(kinds), "refs": sorted(refs)}


def main() -> int:
    rows, best = collect()
    counts = Counter(v["status"] for v in best.values())
    dangle = dangling(SUBSET)
    report = {
        "declaredRows": len(rows),
        "uniqueDeclared": len(best),
        "uniqueByStatus": dict(counts),
        "absent": sorted(k for k, v in best.items() if v["status"] == "absent"),
        "aliasVersionGaps": {k: v["file"] for k, v in sorted(best.items()) if v["status"] == "alias_version"},
        "dangling": {k: v for k, v in dangle.items() if k != "refs"},
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if "--write" in sys.argv:
        path = TBOX / "import_coverage.json"
        prev = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        previous_absent = {row["iri"]: row for row in prev.get("absent", [])}
        previous_gaps = {row["iri"]: row for row in prev.get("aliasVersion", [])}
        coverage = {
            "schema": "bev-v2-import-coverage/1",
            "date": prev.get("date", "2026-11-11"),
            "basis": prev.get("basis", "owl:imports and owl:versionIRI derived from pinned files"),
            "generatedBy": "v2/tbox/audit_imports.py",
            "counts": dict(counts),
            "uniqueDeclared": len(best),
            "absent": [
                {
                    "iri": k,
                    "reason": previous_absent.get(k, {}).get("reason", "TODO"),
                    "note": previous_absent.get(k, {}).get("note", "TODO"),
                }
                for k in sorted(k for k, v in best.items() if v["status"] == "absent")
            ],
            "aliasVersion": [
                {
                    "iri": k,
                    "pinnedFile": v["file"],
                    "note": previous_gaps.get(k, {}).get("note", "TODO"),
                }
                for k, v in sorted(best.items()) if v["status"] == "alias_version"
            ],
            "aliasExact": [{"iri": k, "pinnedFile": v["file"]} for k, v in sorted(best.items()) if v["status"] == "alias_exact"],
            "dangling": {
                "total": dangle["total"],
                "byKind": dangle["byKind"],
                "note": prev.get("dangling", {}).get("note", "No unresolved non-builtin restriction references."),
            },
        }
        path.write_text(json.dumps(coverage, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
