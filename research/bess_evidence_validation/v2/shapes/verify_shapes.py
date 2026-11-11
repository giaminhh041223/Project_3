"""Verify W1.6 SHACL shapes against v1 profile terms and runtime fixtures."""

from __future__ import annotations

import sys
from pathlib import Path

from rdflib import Graph, RDF, URIRef
from rdflib.namespace import SH

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "v2" / "shapes" / "v2.ttl"
PROFILE = ROOT / "profile" / "bev.ttl"
BEV = "urn:bev:"

REQUIRED = {
    "V2ClaimShape": {"subject", "quantityKind", "quantityDefinition", "rawValue", "rawUnitText", "unitIri", "assertionType", "claimUse", "context", "sourceEvidence", "origin"},
    "V2AssetShape": {"entityLevel", "partOf"},
    "V2EvidenceShape": {"evidenceType", "sourceLocator", "hash"},
    "V2ContextShape": {"policyId", "temperatureC", "cRate", "socWindow"},
    "V2ComparisonGroupShape": {"claim", "policyId"},
}
CORE_TERMS = {
    "subject", "quantityKind", "quantityDefinition", "rawValue", "rawUnitText",
    "assertionType", "claimUse", "context", "sourceEvidence", "entityLevel",
    "partOf", "evidenceType", "sourceLocator", "hash", "claim", "policyId", "origin", "unitIri", "temperatureC", "cRate", "socWindow",
}
TARGET_CLASSES = {"TechnicalClaim", "Asset", "EvidenceItem", "ComparisonContext", "ComparisonGroup"}

VALID = """
@prefix bev: <urn:bev:> .
@prefix ex: <urn:test:> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ex:ctx a bev:ComparisonContext ; bev:policyId "P1" ; bev:temperatureC 25.0 ; bev:cRate 1.0 ; bev:socWindow "0-100" .
ex:ev a bev:EvidenceItem ; bev:evidenceType "MeasurementRecord" ; bev:sourceLocator "file#x" ; bev:hash "abc" .
ex:asset a bev:Asset ; bev:entityLevel "cell" .
ex:c1 a bev:TechnicalClaim ; bev:subject ex:asset ; bev:quantityKind ex:Voltage ; bev:quantityDefinition "test-reference" ; bev:rawValue 4.2 ; bev:rawUnitText "V" ; bev:assertionType "measured" ; bev:claimUse "comparison" ; bev:context ex:ctx ; bev:sourceEvidence ex:ev ; bev:origin "reconstructed" .
ex:c2 a bev:TechnicalClaim ; bev:subject ex:asset ; bev:quantityKind ex:Voltage ; bev:quantityDefinition "test-reference" ; bev:rawValue 4.2 ; bev:rawUnitText "V" ; bev:assertionType "measured" ; bev:claimUse "comparison" ; bev:context ex:ctx ; bev:sourceEvidence ex:ev ; bev:origin "reconstructed" .
ex:g a bev:ComparisonGroup ; bev:claim ex:c1, ex:c2 ; bev:policyId "P1" .
"""

INVALID = VALID + """
ex:c3 a bev:TechnicalClaim ; bev:subject ex:asset ; bev:quantityKind ex:StateOfCharge ; bev:quantityDefinition "test-reference" ; bev:rawValue 0.5 ; bev:rawUnitText "%" ; bev:assertionType "measured" ; bev:claimUse "descriptive" ; bev:context ex:ctx ; bev:sourceEvidence ex:ev ; bev:origin "reconstructed" .
ex:c4 a bev:TechnicalClaim ; bev:subject ex:asset ; bev:quantityKind ex:SOC_estimate ; bev:quantityDefinition "test-reference" ; bev:rawValue 0.5 ; bev:rawUnitText "%" ; bev:assertionType "measured" ; bev:claimUse "descriptive" ; bev:context ex:ctx ; bev:sourceEvidence ex:ev ; bev:origin "reconstructed" .
ex:c5 a bev:TechnicalClaim ; bev:subject ex:asset ; bev:quantityKind ex:SOC ; bev:quantityDefinition "test-reference" ; bev:rawValue 0.5 ; bev:rawUnitText "%" ; bev:assertionType "measured" ; bev:claimUse "descriptive" ; bev:context ex:ctx ; bev:sourceEvidence ex:ev ; bev:origin "reconstructed" .
"""


def main() -> int:
    shapes = Graph(); shapes.parse(PATH)
    profile = Graph(); profile.parse(PROFILE)
    failures: list[str] = []
    if len(list(shapes.subjects(RDF.type, SH.NodeShape))) < 6:
        failures.append("less than 6 node shapes")
    for name, paths in REQUIRED.items():
        shape = URIRef(BEV + name)
        if (shape, RDF.type, SH.NodeShape) not in shapes:
            failures.append(f"missing shape {name}")
            continue
        declared = set()
        for prop in shapes.objects(shape, SH.property):
            for path in shapes.objects(prop, SH.path):
                declared.add(str(path).removeprefix(BEV))
        missing = paths - declared
        if missing:
            failures.append(f"{name} missing paths: {sorted(missing)}")
    for cls in TARGET_CLASSES:
        if not any(profile.objects(URIRef(BEV + cls), RDF.type)):
            failures.append(f"profile missing target class {cls}")
    for term in CORE_TERMS:
        if not any(profile.predicate_objects(URIRef(BEV + term))):
            failures.append(f"profile missing term {term}")
    # Level enum must include system/sample.
    text = PATH.read_text(encoding="utf-8")
    for token in ('"system"', '"sample"'):
        if token not in text:
            failures.append(f"asset level enum missing {token}")

    try:
        import pyshacl
        valid_graph = Graph(); valid_graph.parse(data=VALID, format="turtle")
        invalid_graph = Graph(); invalid_graph.parse(data=INVALID, format="turtle")
        conforms_valid, _, _ = pyshacl.validate(valid_graph, shacl_graph=shapes, inference="rdfs")
        conforms_invalid, _, report = pyshacl.validate(invalid_graph, shacl_graph=shapes, inference="rdfs")
        if not conforms_valid:
            failures.append("valid fixture does not conform")
        if conforms_invalid:
            failures.append("invalid SoC fixture unexpectedly conforms")
        print(f"pyshacl: valid={conforms_valid} invalid_conforms={conforms_invalid}")
    except Exception as exc:
        failures.append(f"SHACL runtime failed: {exc}")

    print(f"node shapes: {len(list(shapes.subjects(RDF.type, SH.NodeShape)))}")
    print(f"Failures: {len(failures)}")
    for item in failures:
        print(" -", item)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
