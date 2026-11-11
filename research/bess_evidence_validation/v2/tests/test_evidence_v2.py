"""W3.6 tests: evidence adequacy profiles."""

from __future__ import annotations

import unittest

from v2.rules.evidence_v2 import ClaimRef, EvidenceRecord, assess_evidence, PASS, INS


class EvidenceTests(unittest.TestCase):
    def test_published_documented(self):
        result = assess_evidence(
            ClaimRef("C1", "cell:1", "published"),
            [EvidenceRecord("E1", "SourceDocument", publisher="P", document="D", source_locator="loc")],
        )
        self.assertEqual(result["profile"], "documented")
        self.assertEqual(result["status"], PASS)

    def test_measured_reported(self):
        result = assess_evidence(
            ClaimRef("C1", "cell:1", "measured"),
            [EvidenceRecord("E1", "MeasurementRecord", test_id="T1", subject="cell:1", method="cc", source="lab", source_locator="loc")],
        )
        self.assertEqual(result["profile"], "reported-test")
        self.assertEqual(result["status"], PASS)

    def test_quality_requires_qualified(self):
        result = assess_evidence(
            ClaimRef("C1", "cell:1", "measured", "quality-qualified"),
            [EvidenceRecord("E1", "MeasurementRecord", test_id="T1", subject="cell:1", method="cc", source="lab", source_locator="loc")],
        )
        self.assertEqual(result["profile"], "reported-test")
        self.assertEqual(result["status"], INS)

    def test_qualified_passes(self):
        result = assess_evidence(
            ClaimRef("C1", "cell:1", "measured", "quality-qualified"),
            [EvidenceRecord("E1", "QualifiedMeasurement", test_id="T1", subject="cell:1", method="cc", source="lab", source_locator="loc", equipment="EQ", calibration="CAL", sample="S1")],
        )
        self.assertEqual(result["status"], PASS)

    def test_derived_requires_derivation(self):
        result = assess_evidence(
            ClaimRef("C1", "cell:1", "derived"),
            [EvidenceRecord("E1", "DerivationRecord", formula="f", inputs=("C0",), units=("Wh",))],
        )
        self.assertEqual(result["profile"], "derivation")
        self.assertEqual(result["status"], PASS)

    def test_missing_locator_is_insufficient(self):
        result = assess_evidence(
            ClaimRef("C1", "cell:1", "measured"),
            [EvidenceRecord("E1", "MeasurementRecord", test_id="T1", subject="cell:1", method="cc", source="lab")],
        )
        self.assertEqual(result["status"], INS)
        self.assertTrue(any("sourceLocator" in x for x in result["missing"]))

    def test_subject_mismatch_is_insufficient(self):
        result = assess_evidence(
            ClaimRef("C1", "cell:1", "published"),
            [EvidenceRecord("E1", "SourceDocument", publisher="P", document="D", source_locator="loc", subject="pack:1")],
        )
        self.assertEqual(result["status"], INS)
        self.assertTrue(any("subject_mismatch" in x for x in result["missing"]))

    def test_empty_and_unknown_never_inconsistent(self):
        self.assertEqual(assess_evidence(ClaimRef("C1", "cell:1", "published"), [])["status"], INS)
        result = assess_evidence(ClaimRef("C1", "cell:1", "published"), [EvidenceRecord("E1", "Other")])
        self.assertEqual(result["status"], INS)
        self.assertTrue(result["neverInconsistent"])


if __name__ == "__main__":
    unittest.main()
