"""W3.1 tests: claim schema v2."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / "v2" / "schema" / "claim_v2.json").read_text(encoding="utf-8"))
VALID = {
    "claimId": "CL-1",
    "subject": "urn:bev:cell:CI-1",
    "quantityKind": "http://qudt.org/vocab/quantitykind/Voltage",
    "quantityDefinition": "test-reference",
    "rawValue": 4.2,
    "rawUnitText": "V",
    "unitIri": "http://qudt.org/vocab/unit/V",
    "assertionType": "measured",
    "claimUse": "comparison",
    "contextId": "CTX-1",
    "sourceEvidence": ["EV-1"],
    "origin": "reconstructed",
}


class ClaimSchemaTests(unittest.TestCase):
    def setUp(self):
        Draft202012Validator.check_schema(SCHEMA)
        self.validator = Draft202012Validator(SCHEMA)

    def test_valid_claim(self):
        self.validator.validate(VALID)

    def test_missing_evidence_rejected(self):
        bad = dict(VALID)
        bad.pop("sourceEvidence")
        with self.assertRaises(Exception):
            self.validator.validate(bad)

    def test_bad_definition_rejected(self):
        bad = dict(VALID, quantityDefinition="best")
        with self.assertRaises(Exception):
            self.validator.validate(bad)

    def test_bad_origin_rejected(self):
        bad = dict(VALID, origin="real")
        with self.assertRaises(Exception):
            self.validator.validate(bad)

    def test_empty_raw_value_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(VALID, rawValue=""))

    def test_missing_origin_rejected(self):
        bad = dict(VALID)
        bad.pop("origin")
        with self.assertRaises(Exception):
            self.validator.validate(bad)

    def test_extra_property_rejected(self):
        bad = dict(VALID, extraField="x")
        with self.assertRaises(Exception):
            self.validator.validate(bad)

    def test_missing_subject_and_context_rejected(self):
        for field in ("subject", "contextId"):
            bad = dict(VALID)
            bad.pop(field)
            with self.assertRaises(Exception):
                self.validator.validate(bad)

    def test_empty_evidence_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(VALID, sourceEvidence=[]))

    def test_bad_assertion_and_use_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(VALID, assertionType="estimated"))
        with self.assertRaises(Exception):
            self.validator.validate(dict(VALID, claimUse="marketing"))

    def test_derived_requires_derived_from(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(VALID, assertionType="derived"))
        self.validator.validate(dict(VALID, assertionType="derived", derivedFrom=["CL-0"], algorithm="capacity-sum", algorithmVersion="1.0", inputs=["CL-1"]))

    def test_uncertainty_negative_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(VALID, uncertainty={"value": -1, "unit": "V"}))

    def test_soc_quantity_not_rejected_by_schema(self):
        # Scope guard is SHACL/rule; JSON Schema only types the claim.
        self.validator.validate(dict(VALID, quantityKind="urn:test:StateOfCharge"))


if __name__ == "__main__":
    unittest.main()
