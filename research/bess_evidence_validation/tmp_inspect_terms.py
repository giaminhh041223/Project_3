import json, re
from pathlib import Path
from rdflib import Graph, RDF, RDFS, OWL, SKOS, URIRef, Namespace
EMMO = Namespace("https://w3id.org/emmo#")
DEF = [SKOS.definition, RDFS.comment, EMMO["EMMO_967080e5_2f42_4eb2_a3a9_c58143e835f9"], EMMO["EMMO_c7b62dd7_063a_4c2a_8504_42f7264ba83f"]]
UP = Path("v2/tbox/upstream")
pins = json.loads(Path("v3/tbox/onto_pins_v3.json").read_text(encoding="utf-8"))
cache = {}
for t in pins["terms"]:
    src = t["sourceFile"]
    if src not in cache:
        g = Graph(); g.parse(UP/src); cache[src]=g
    g = cache[src]
    iri = URIRef(t["term"])
    isclass = (iri, RDF.type, OWL.Class) in g
    labels = [str(o) for p in (SKOS.prefLabel, RDFS.label) for o in g.objects(iri,p)]
    defs = []
    for p in DEF:
        for o in g.objects(iri,p):
            defs.append((p.split('#')[-1].split('/')[-1], str(o)))
    print("="*100)
    print(t["prefLabel"], "|", src, "| owl:Class:", isclass)
    print("  IRI:", t["term"])
    print("  labels in src:", labels)
    print("  defs in src:", len(defs))
    for pred, d in defs:
        print("   -", pred, ":", re.sub(r"\s+"," ",d)[:300])
    print("  pin excerpt:", t["definitionExcerpt"][:200])
    # does the excerpt appear in source definitions?
    ex = t["definitionExcerpt"].strip().rstrip(".")
    hit = any(ex[:80].lower() in re.sub(r"\s+"," ",d).lower() for _, d in defs)
    print("  EXCERPT FOUND IN SOURCE:", hit, "| required:", t["definitionRequired"])
    subs = [(o.n3() if isinstance(o, URIRef) else "[bnode]") for o in g.objects(iri, RDFS.subClassOf)]
    print("  subClassOf count:", len(subs), subs[:4])
