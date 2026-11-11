"""W3.2 tests: Measurement/Test/SourceRef schema."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / "v2" / "schema" / "measurement_v2.json").read_text(encoding="utf-8"))
SOURCE = {"sourceId": "SRC-1", "locator": "file#row-4", "hash": "abc123"}
MEASUREMENT = {
    "measurementId": "M-1",
    "subject": "urn:bev:cell:CI-1",
    "quantityKind": "http://qudt.org/vocab/quantitykind/Voltage",
    "value": 4.2,
    "unit": "V",
    "testId": "T-1",
    "sourceRef": SOURCE,
}
TEST = {"testId": "T-1", "method": "constant-current", "sourceRef": SOURCE}


class MeasurementSchemaTests(unittest.TestCase):
    def setUp(self):
        Draft202012Validator.check_schema(SCHEMA)
        self.validator = Draft202012Validator(SCHEMA)

    def test_source_ref(self):
        self.validator.validate(SOURCE)

    def test_measurement(self):
        self.validator.validate(MEASUREMENT)

    def test_test(self):
        self.validator.validate(TEST)

    def test_missing_hash_rejected(self):
        source = {"sourceId": "SRC-1", "locator": "file#row-4"}
        with self.assertRaises(Exception):
            self.validator.validate(dict(MEASUREMENT, sourceRef=source))

    def test_missing_locator_rejected(self):
        source = {"sourceId": "SRC-1", "hash": "abc"}
        with self.assertRaises(Exception):
            self.validator.validate(dict(MEASUREMENT, sourceRef=source))

    def test_empty_value_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(MEASUREMENT, value=""))

    def test_extra_field_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(MEASUREMENT, extra="x"))

    def test_test_missing_method_or_source_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate({"testId": "T-1", "sourceRef": SOURCE})
        with self.assertRaises(Exception):
            self.validator.validate({"testId": "T-1", "method": "cc"})

    def test_measurement_missing_test_or_source_rejected(self):
        missing_test = dict(MEASUREMENT)
        missing_test.pop("testId")
        with self.assertRaises(Exception):
            self.validator.validate(missing_test)
        missing_source = dict(MEASUREMENT)
        missing_source.pop("sourceRef")
        with self.assertRaises(Exception):
            self.validator.validate(missing_source)

    def test_negative_uncertainty_rejected(self):
        with self.assertRaises(Exception):
            self.validator.validate(dict(MEASUREMENT, uncertainty={"value": -0.1, "unit": "V"}))


if __name__ == "__main__":
    unittest.main()
