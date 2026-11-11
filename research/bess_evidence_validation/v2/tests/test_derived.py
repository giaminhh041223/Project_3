"""W3.4 tests: DerivedClaim model."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator
from v2.model.derived import DerivedClaim

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / "v2" / "schema" / "claim_v2.json").read_text(encoding="utf-8"))


def claim(**overrides):
    base = dict(
        claim_id="CL-D1",
        subject="urn:bev:cell:CI-1",
        quantity_kind="http://qudt.org/vocab/quantitykind/Energy",
        quantity_definition="test-reference",
        value=10.0,
        unit="Wh",
        context_id="CTX-1",
        source_evidence=("EV-1",),
        derived_from=("CL-1", "CL-2"),
        algorithm="capacity-sum",
        algorithm_version="1.0",
        inputs=("M-1", "M-2"),
    )
    base.update(overrides)
    return DerivedClaim(**base)


class DerivedClaimTests(unittest.TestCase):
    def test_valid_and_schema(self):
        data = claim().to_dict()
        Draft202012Validator(SCHEMA).validate(data)
        self.assertEqual(data["assertionType"], "derived")

    def test_missing_algorithm(self):
        with self.assertRaises(ValueError):
            claim(algorithm="")

    def test_missing_derived_from(self):
        with self.assertRaises(ValueError):
            claim(derived_from=())

    def test_missing_inputs(self):
        with self.assertRaises(ValueError):
            claim(inputs=())

    def test_negative_uncertainty(self):
        with self.assertRaises(ValueError):
            claim(uncertainty_value=-1, uncertainty_unit="Wh")

    def test_uncertainty_unit_required(self):
        with self.assertRaises(ValueError):
            claim(uncertainty_value=1)

    def test_forbidden_quantity(self):
        with self.assertRaises(ValueError):
            claim(quantity_kind="urn:test:StateOfCharge")

    def test_forbidden_short_forms_and_spaces(self):
        for kind in ("urn:test:SOC", "urn:test:State of Charge", "urn:test:RUL"):
            with self.assertRaises(ValueError):
                claim(quantity_kind=kind)

    def test_uncertainty_unit_type(self):
        with self.assertRaises(ValueError):
            claim(uncertainty_value=1, uncertainty_unit=5)
        with self.assertRaises(ValueError):
            claim(uncertainty_unit="Wh")

    def test_bad_origin(self):
        with self.assertRaises(ValueError):
            claim(origin="real")


if __name__ == "__main__":
    unittest.main()
