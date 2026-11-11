"""W3.5 tests: PROV-O alignment."""

from __future__ import annotations

import unittest
from pathlib import Path

from rdflib import Graph, OWL, RDFS, URIRef

ROOT = Path(__file__).resolve().parents[2]
BEV = "urn:bev:"
PROV = "http://www.w3.org/ns/prov#"
REQUIRED = [
    ("TechnicalClaim", RDFS.subClassOf, "Entity"),
    ("EvidenceItem", RDFS.subClassOf, "Entity"),
    ("Assessment", RDFS.subClassOf, "Entity"),
    ("Measurement", RDFS.subClassOf, "Entity"),
    ("Test", RDFS.subClassOf, "Activity"),
    ("sourceEvidence", RDFS.subPropertyOf, "wasDerivedFrom"),
    ("derivedFrom", RDFS.subPropertyOf, "wasDerivedFrom"),
    ("measurement", RDFS.subPropertyOf, "used"),
]


class ProvMappingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = Graph()
        cls.g.parse(ROOT / "v2" / "profile" / "prov_mapping.ttl")

    def test_required_alignments(self):
        for source, pred, target in REQUIRED:
            with self.subTest(source=source):
                self.assertIn((URIRef(BEV + source), pred, URIRef(PROV + target)), self.g)

    def test_no_owl_same_as(self):
        self.assertFalse(list(self.g.triples((None, OWL.sameAs, None))))

    def test_no_soc_soh_terms(self):
        text = " ".join(str(s).lower() for s in self.g.subjects())
        for token in ("stateofcharge", "stateofhealth", "soh", "soc"):
            self.assertNotIn(token, text)


if __name__ == "__main__":
    unittest.main()
