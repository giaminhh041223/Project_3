from __future__ import annotations

from pathlib import Path
import sys
import unittest
import tempfile
import json
import shutil
from dataclasses import replace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bev.benchmark import MVP_PREFIXES, benchmark
from bev.engine import run_bundle
from bev.model import Bundle, Evidence
from bev.rdf_export import export_bundle
from bev.rdf_import import load_assessments, load_bundle as load_bundle_rdf
from bev.rules import INC, INS, NC, PASS, run_r02, run_r03, run_r04, run_r05
from bev.units import canonical_value, unit_compatible
from rdflib import Graph

try:
    from pyshacl import validate as shacl_validate
except ImportError:  # optional dependency; test is skipped outside .venv-bto
    shacl_validate = None


class UnitTests(unittest.TestCase):
    def test_energy_unit_compatibility(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        claim = bundle.claims["byd-stack-usable-energy"]
        ok, qkey, unit = unit_compatible(claim)
        self.assertTrue(ok)
        self.assertEqual(qkey, "Energy")
        self.assertEqual(unit, "kWh")

    def test_wrong_dimension_is_rejected(self):
        bundle = Bundle.load(ROOT / "cases/test/T-001/input")
        claim = bundle.claims["t1-energy-wrong-unit"]
        ok, qkey, unit = unit_compatible(claim)
        self.assertFalse(ok)
        self.assertEqual(unit, "A")

    def test_unknown_unit_iri_is_insufficient(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        claim = replace(
            bundle.claims["byd-stack-usable-energy"],
            unit_iri="urn:custom:unit",
            raw_unit_text="",
        )
        bundle.claims[claim.claim_id] = claim
        result = run_r02(bundle)
        row = next(item for item in result if item["focus"]["claimId"] == claim.claim_id)
        self.assertEqual(row["status"], INS)

    def test_iri_raw_unit_conflict_is_inconsistent(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        claim = replace(
            bundle.claims["byd-stack-usable-energy"],
            raw_unit_text="MWh",
            unit_iri="unit:KiloW-HR",
        )
        bundle.claims[claim.claim_id] = claim
        result = run_r02(bundle)
        row = next(item for item in result if item["focus"]["claimId"] == claim.claim_id)
        self.assertEqual(row["status"], INC)

    def test_si_prefix_case_is_not_folded(self):
        # v1.1.1 (ER21): "mWh" was read as MWh (1e9 off) and "MΩ" as mΩ.
        base = Bundle.load(ROOT / "cases/dev/B-001/input").claims["byd-stack-usable-energy"]
        for quantity, text, expected in (
            ("Energy", "mWh", 5e-6), ("Energy", "MWh", 5000.0), ("Energy", "KWH", 5.0),
            ("Resistance", "MΩ", 5e6), ("Resistance", "mΩ", 0.005),
            ("ElectricCharge", "mAh", 5.0), ("ElectricCharge", "MAh", None),
        ):
            claim = replace(base, quantity_kind=f"quantitykind:{quantity}", raw_value=5,
                            raw_unit_text=text, unit_iri=None)
            with self.subTest(text=text):
                got = canonical_value(claim)
                self.assertIsNone(got) if expected is None else self.assertAlmostEqual(got, expected, places=12)

    def test_kelvin_is_never_converted_silently(self):
        base = Bundle.load(ROOT / "cases/dev/B-001/input").claims["byd-stack-usable-energy"]
        claim = replace(base, quantity_kind="quantitykind:Temperature", raw_value=298.15,
                        raw_unit_text="K", unit_iri=None)
        self.assertIsNone(canonical_value(claim))

    def test_parent_level_invalid_is_inconsistent(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        parent = bundle.assets["asset:byd-hvs-5.1"]
        bundle.assets[parent.asset_id] = replace(parent, level="battery")
        result = run_r03(bundle)
        row = next(item for item in result if item["focus"]["claimId"] == "byd-module-usable-energy")
        self.assertEqual(row["status"], INC)

    def test_r01_flags_duplicate_id_and_absent_source_evidence_key(self):
        # v1.1 (ER14, ER13): duplicate claimId is an R01 finding, not a load error;
        # an absent sourceEvidence key is R01 missing, while an explicit [] is left to R04.
        with tempfile.TemporaryDirectory() as tmp:
            src = ROOT / "cases/dev/B-001/input"
            dst = Path(tmp) / "input"
            shutil.copytree(src, dst)
            claims = json.loads((dst / "claims.json").read_text(encoding="utf-8"))
            claims.append(dict(claims[0]))
            del claims[1]["sourceEvidence"]
            (dst / "claims.json").write_text(json.dumps(claims), encoding="utf-8")
            r01 = {a["focus"]["claimId"]: a["status"] for a in run_bundle(Bundle.load(dst), "B3")["assessments"]
                   if a["ruleId"] == "R01"}
            self.assertEqual(r01[claims[0]["claimId"]], INC)
            self.assertEqual(r01[claims[1]["claimId"]], INS)
            self.assertEqual(r01[claims[2]["claimId"]], PASS)

    def test_canonical_conversion(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        self.assertAlmostEqual(canonical_value(bundle.claims["byd-stack-usable-energy"]), 5.12)
        self.assertAlmostEqual(canonical_value(bundle.claims["byd-module-nominal-voltage"]), 102.4)


class RuleTests(unittest.TestCase):
    def test_valid_byD_has_no_findings(self):
        result = run_bundle(Bundle.load(ROOT / "cases/dev/B-001/input"), "B3")
        self.assertEqual(result["counts"][INC], 0)
        self.assertEqual(result["counts"][INS], 0)
        self.assertEqual(result["counts"][NC], 0)

    def test_r04_never_inconsistent(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-004/input")
        for assessment in run_r04(bundle):
            self.assertNotEqual(assessment["status"], INC)

    def test_r04_qualified_measurement_passes(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        bundle.evidence["ev-q"] = Evidence(
            evidence_id="ev-q",
            type="QualifiedMeasurement",
            test_id="q-1",
            subject="asset:byd-hvs-5.1",
            method="qualified test",
            source="lab",
            source_locator="lab:q-1",
            equipment="tester",
            calibration="cal-1",
            sample="stack-1",
            applies_to_subject="asset:byd-hvs-5.1",
        )
        claim = replace(
            bundle.claims["byd-stack-usable-energy"],
            assertion_type="measured",
            claim_use="quality-qualified",
            source_evidence=["ev-q"],
        )
        bundle.claims[claim.claim_id] = claim
        row = next(item for item in run_r04(bundle) if item["focus"]["claimId"] == claim.claim_id)
        self.assertEqual(row["status"], PASS)

    def test_r04_derivation_passes(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        bundle.evidence["ev-derive"] = Evidence(
            evidence_id="ev-derive",
            type="DerivationRecord",
            formula="E = P*t",
            inputs=["input-a"],
            units=["kWh"],
            source="calculation",
        )
        claim = replace(
            bundle.claims["byd-stack-usable-energy"],
            assertion_type="derived",
            claim_use="descriptive",
            source_evidence=["ev-derive"],
        )
        bundle.claims[claim.claim_id] = claim
        row = next(item for item in run_r04(bundle) if item["focus"]["claimId"] == claim.claim_id)
        self.assertEqual(row["status"], PASS)

    def test_effective_use_in_comparison_group(self):
        bundle = Bundle.load(ROOT / "cases/test/T-004/input")
        by_claim = {a["focus"]["claimId"]: a for a in run_r04(bundle)}
        check = by_claim["t4-a"]["checks"][0]
        self.assertEqual(check["effectiveUse"], "comparison")
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        by_claim = {a["focus"]["claimId"]: a for a in run_r04(bundle)}
        self.assertEqual(by_claim["byd-stack-usable-energy"]["checks"][0]["effectiveUse"], "descriptive")

    def test_dev_evidence_insufficiency(self):
        result = run_bundle(Bundle.load(ROOT / "cases/dev/B-004/input"), "B3")
        self.assertEqual(result["counts"][INS], 4)

    def test_unit_and_definition_errors(self):
        result = run_bundle(Bundle.load(ROOT / "cases/test/T-001/input"), "B3")
        self.assertEqual(result["counts"][INC], 3)
        self.assertEqual(result["counts"][INS], 2)

    def test_entity_errors(self):
        result = run_bundle(Bundle.load(ROOT / "cases/test/T-002/input"), "B3")
        self.assertEqual(result["counts"][INC], 5)
        self.assertEqual(result["counts"][INS], 0)

    def test_comparability_statuses(self):
        result = run_bundle(Bundle.load(ROOT / "cases/test/T-003/input"), "B3")
        self.assertEqual(result["counts"][NC], 2)
        self.assertEqual(result["counts"][INS], 3)

    def test_comparability_field_values(self):
        result = run_bundle(Bundle.load(ROOT / "cases/test/T-004/input"), "B3")
        r05 = [a for a in result["assessments"] if a["ruleId"] == "R05"]
        self.assertTrue(r05)
        for item in r05:
            self.assertIn(item["comparability"], {"comparable", "not_comparable", "unknown"})
        self.assertEqual({a["comparability"] for a in r05}, {"comparable"})

    def test_context_subject_mismatch_not_comparable(self):
        bundle = Bundle.load(ROOT / "cases/test/T-004/input")
        ctx = bundle.contexts["c-same-1"]
        bundle.contexts[ctx.context_id] = replace(ctx, subject="asset:other")
        results, _ = run_r05(bundle)
        row = next(item for item in results if item["focus"].get("comparisonGroupId") == "CG-conflict")
        self.assertEqual(row["status"], NC)

    def test_r06_wh_to_kwh_within_tolerance(self):
        bundle = Bundle.load(ROOT / "cases/test/T-004/input")
        claim = bundle.claims["t4-d"]
        bundle.claims["t4-d"] = replace(
            claim,
            raw_value=5110,
            raw_unit_text="Wh",
            unit_iri="unit:W-HR",
        )
        result = run_bundle(bundle, "B3")
        row = next(
            item for item in result["assessments"]
            if item["ruleId"] == "R06" and item["focus"].get("comparisonGroupId") == "CG-within"
        )
        self.assertEqual(row["status"], PASS)

    def test_not_comparable_does_not_create_r06(self):
        result = run_bundle(Bundle.load(ROOT / "cases/test/T-003/input"), "B3")
        r06 = [a for a in result["assessments"] if a["ruleId"] == "R06"]
        self.assertEqual(r06, [])

    def test_conflict_and_within_tolerance(self):
        result = run_bundle(Bundle.load(ROOT / "cases/test/T-004/input"), "B3")
        r06 = [a for a in result["assessments"] if a["ruleId"] == "R06"]
        statuses = {a["focus"]["comparisonGroupId"]: a["status"] for a in r06}
        self.assertEqual(statuses["CG-conflict"], INC)
        self.assertEqual(statuses["CG-within"], PASS)

    def test_assessment_hash_stable(self):
        bundle = Bundle.load(ROOT / "cases/test/T-004/input")
        first = run_bundle(bundle, "B3")
        second = run_bundle(Bundle.load(ROOT / "cases/test/T-004/input"), "B3")
        self.assertEqual(
            [a["assessmentHash"] for a in first["assessments"]],
            [a["assessmentHash"] for a in second["assessments"]],
        )


class BenchmarkTests(unittest.TestCase):
    def test_benchmark_profiles(self):
        result = benchmark(ROOT / "cases", split="test", profiles=["B0", "B0P", "B1", "B2", "B3"], prefixes=MVP_PREFIXES)
        self.assertEqual(result["profiles"]["B3"]["micro"]["f1"], 1.0)
        self.assertEqual(result["profiles"]["B0"]["micro"]["recall"], 0.1)

    def test_input_does_not_contain_labels(self):
        for input_file in (ROOT / "cases").rglob("input/*.json"):
            text = input_file.read_text(encoding="utf-8").lower()
            self.assertNotIn("expected_assessment", text)
            self.assertNotIn("expected_finding", text)


class RDFTests(unittest.TestCase):
    def test_export_parses_and_contains_claims(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        result = run_bundle(bundle, "B3")
        with tempfile.TemporaryDirectory() as tmp:
            path = export_bundle(bundle, Path(tmp) / "bundle.ttl", result)
            graph = Graph()
            graph.parse(path, format="turtle")
            self.assertGreater(len(graph), 0)
            self.assertIn("byd-stack-usable-energy", path.read_text(encoding="utf-8"))

    @unittest.skipUnless(shacl_validate is not None, "pyshacl not installed")
    def test_shacl_b001_conforms(self):
        bundle = Bundle.load(ROOT / "cases/dev/B-001/input")
        result = run_bundle(bundle, "B3")
        with tempfile.TemporaryDirectory() as tmp:
            path = export_bundle(bundle, Path(tmp) / "bundle.ttl", result)
            data = Graph(); data.parse(path, format="turtle")
            shapes = Graph(); shapes.parse(ROOT / "shapes/structural.ttl", format="turtle")
            conforms, _, _ = shacl_validate(data, shacl_graph=shapes, inference="rdfs")
            self.assertTrue(conforms)

    def test_rdf_roundtrip_preserves_bundle_and_counts(self):
        original = Bundle.load(ROOT / "cases/test/T-004/input")
        result = run_bundle(original, "B3")
        with tempfile.TemporaryDirectory() as tmp:
            path = export_bundle(original, Path(tmp) / "bundle.ttl", result)
            imported = load_bundle_rdf(path, original.manifest)
            self.assertEqual(set(original.claims), set(imported.claims))
            self.assertEqual(set(original.assets), set(imported.assets))
            self.assertEqual(set(original.evidence), set(imported.evidence))
            self.assertEqual(set(original.contexts), set(imported.contexts))
            self.assertEqual(set(original.policies), set(imported.policies))
            self.assertEqual(len(original.comparison_groups), len(imported.comparison_groups))
            imported_result = run_bundle(imported, "B3")
            self.assertEqual(result["counts"], imported_result["counts"])

    def test_rdf_assessment_roundtrip(self):
        bundle = Bundle.load(ROOT / "cases/test/T-004/input")
        result = run_bundle(bundle, "B3")
        with tempfile.TemporaryDirectory() as tmp:
            path = export_bundle(bundle, Path(tmp) / "bundle.ttl", result)
            imported = load_assessments(path)
            self.assertEqual(len(imported), len(result["assessments"]))
            def key(a):
                f = a.get("focus", {})
                return (a["ruleId"], f.get("claimId"), f.get("leftClaim"), f.get("rightClaim"), a["status"])
            self.assertEqual({key(a) for a in imported}, {key(a) for a in result["assessments"]})

    def test_manually_authored_rdf_bundle(self):
        manifest = json.loads((ROOT / "cases/rdf/B-00-rdf/manifest.json").read_text(encoding="utf-8"))
        bundle = load_bundle_rdf(ROOT / "cases/rdf/B-00-rdf/bundle.ttl", manifest)
        self.assertEqual(set(bundle.claims), {"rdf-byd-energy", "rdf-byd-voltage"})
        result = run_bundle(bundle, "B3")
        self.assertEqual(result["counts"][INC], 0)
        self.assertEqual(result["counts"][INS], 0)


if __name__ == "__main__":
    unittest.main()
