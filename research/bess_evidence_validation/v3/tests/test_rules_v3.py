"""Tests for V3 rules: comparability, fade, conflict, abstention, trace."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from v3.report import trace_v3
from v3.rules import abstain_v3, comparability_v3, conflict_v3, fade_v3, policy

FIX = Path(__file__).resolve().parents[1] / "fixtures" / "stage"


def load(name: str) -> dict:
    return json.loads((FIX / name).read_text(encoding="utf-8"))


def claim_for(rec: dict, claimed: float, claim_class: str = "trajectory") -> dict:
    first = rec["points"][0]
    last = rec["points"][-1]
    key = "cycle" if rec["trajectoryKind"] == "per-cycle" else "checkpointIndex"
    start = first.get(key)
    end = last.get(key)
    return {"claimId": "C3-test", "trajectoryId": rec["trajectoryId"],
            "claimClass": claim_class, "claimedFadePct": claimed,
            "window": {"fromCycle": start, "toCycle": end}}


class ComparabilityTests(unittest.TestCase):
    def test_same_record_comparable(self):
        rec = load("valid_trajectory.json")
        out = comparability_v3.compare(rec, rec)
        self.assertEqual(out["status"], "comparable", out)
        self.assertEqual(out["axes"]["referenceMethod"], "METHOD_EQUAL")

    def test_rate_mismatch(self):
        rec = load("valid_trajectory.json")
        other = json.loads(json.dumps(rec))
        other["measurementRate"] = "1C"
        out = comparability_v3.compare(rec, other)
        self.assertEqual(out["status"], "not_comparable")
        self.assertIn("RATE_MISMATCH", out["reasons"])

    def test_rate_unknown(self):
        rec = load("valid_trajectory.json")
        other = json.loads(json.dumps(rec))
        other["measurementRate"] = "fast"
        out = comparability_v3.compare(rec, other)
        self.assertIn("RATE_UNKNOWN", out["reasons"])

    def test_method_mismatch(self):
        a = load("valid_trajectory.json")
        b = load("valid_checkpoint_trajectory.json")
        out = comparability_v3.compare(a, b)
        self.assertEqual(out["status"], "not_comparable")
        self.assertIn("METHOD_MISMATCH", out["reasons"])

    def test_temperature_mismatch(self):
        a = load("valid_trajectory.json")
        b = json.loads(json.dumps(a))
        b["temperatureBasis"] = "cell 40 C chamber"
        out = comparability_v3.compare(a, b)
        self.assertIn("TEMP_MISMATCH", out["reasons"])

    def test_no_stage_overlap(self):
        def rec(soh):
            return {"measurementRate": "1C", "temperatureBasis": "30 C",
                    "referenceCycle": {"method": "mean-3-cycles"},
                    "evidenceTier": "A", "trajectoryKind": "per-cycle",
                    "points": [{"cycle": i + 1, "capacityAh": 1.0, "soh": soh} for i in range(3)]}

        out = comparability_v3.compare(rec(0.95), rec(0.70))
        self.assertIn("NO_STAGE_OVERLAP", out["reasons"])


class FadeTests(unittest.TestCase):
    def setUp(self):
        self.rec = load("valid_trajectory.json")
        s0, s1 = self.rec["points"][0]["soh"], self.rec["points"][-1]["soh"]
        self.measured = (s0 - s1) / s0 * 100.0

    def test_consistent(self):
        out = fade_v3.evaluate(self.rec, claim_for(self.rec, self.measured))
        self.assertEqual(out["status"], "consistent", out)

    def test_inconsistent(self):
        out = fade_v3.evaluate(self.rec, claim_for(self.rec, self.measured + 10))
        self.assertEqual(out["status"], "inconsistent")

    def test_fade_tolerance_is_capped(self):
        rec = {"trajectoryKind": "per-cycle", "sohDefinition": "D2", "evidenceTier": "A",
               "referenceCycle": {"method": "mean-3-cycles", "indexes": [1, 2, 3], "value": 1.0},
               "points": [{"cycle": 1, "capacityAh": 1.0, "soh": 1.0},
                          {"cycle": 2, "capacityAh": 0.2411, "soh": 0.2411}]}
        claim = {"claimId": "C3-high", "window": {"fromCycle": 1, "toCycle": 2}, "claimedFadePct": 70.89}
        out = fade_v3.evaluate(rec, claim)
        self.assertEqual(out["status"], "inconsistent")

    def test_comparability_soh_definition_axis(self):
        a = load("valid_trajectory.json")
        b = json.loads(json.dumps(a)); b["sohDefinition"] = "D1"
        self.assertIn("SOH_DEFINITION_MISMATCH", comparability_v3.compare(a, b)["reasons"])

    def test_comparability_soc_window_axis(self):
        a = load("valid_trajectory.json")
        b = json.loads(json.dumps(a)); b["socWindowAchieved"] = "10-90% SoC"
        self.assertIn("SOC_WINDOW_MISMATCH", comparability_v3.compare(a, b)["reasons"])

    def test_comparability_protocol_axis(self):
        a = load("valid_trajectory.json"); a["protocol"] = "5.2C(58%)-4C"
        b = json.loads(json.dumps(a)); b["protocol"] = "4.8C(80%)-4.8C"
        self.assertIn("PROTOCOL_MISMATCH", comparability_v3.compare(a, b)["reasons"])
        c = json.loads(json.dumps(a)); c.pop("protocol")
        self.assertIn("PROTOCOL_UNDECLARED", comparability_v3.compare(c, c)["axes"]["protocol"])

    def test_missing_point(self):
        claim = claim_for(self.rec, 5.0)
        claim["window"]["toCycle"] = 999
        out = fade_v3.evaluate(self.rec, claim)
        self.assertEqual(out["status"], "insufficient_evidence")
        self.assertEqual(out["reason"], "MISSING_POINT")

    def test_tier_b_absolute(self):
        out = fade_v3.evaluate(self.rec, claim_for(self.rec, 5.0, claim_class="absoluteCapacity"))
        self.assertEqual(out["status"], "insufficient_evidence")
        self.assertEqual(out["reason"], "TIER_B_ABSOLUTE")

    def test_checkpoint_trajectory(self):
        rec = load("valid_checkpoint_trajectory.json")
        out = fade_v3.evaluate(rec, claim_for(rec, 1.0))
        self.assertEqual(out["amendmentId"], "DEC-V3-007")
        self.assertIn(out["status"], {"consistent", "inconsistent"})


class ConflictTests(unittest.TestCase):
    def setUp(self):
        rec = load("valid_trajectory.json")
        s0, s1 = rec["points"][0]["soh"], rec["points"][-1]["soh"]
        self.measured = (s0 - s1) / s0 * 100.0
        self.rec = rec

    def _result(self, claimed):
        return fade_v3.evaluate(self.rec, claim_for(self.rec, claimed))

    def test_conflict(self):
        a = {"status": "consistent", "measuredFadePct": 20.0}
        b = {"status": "consistent", "measuredFadePct": 25.0}
        out = conflict_v3.resolve(a, b)
        self.assertTrue(out["conflict"])

    def test_consistent(self):
        a = {"status": "consistent", "measuredFadePct": 20.0}
        b = {"status": "consistent", "measuredFadePct": 20.2}
        out = conflict_v3.resolve(a, b)
        self.assertFalse(out["conflict"])

    def test_upstream_abstain(self):
        bad = {"status": "insufficient_evidence", "reason": "MISSING_POINT"}
        out = conflict_v3.resolve(self._result(self.measured), bad)
        self.assertEqual(out["status"], "abstain")
        self.assertEqual(out["reason"], "UPSTREAM_ABSTAIN")

    def test_cell_mismatch(self):
        out = conflict_v3.resolve(self._result(self.measured), self._result(self.measured),
                                 same_cell=False)
        self.assertEqual(out["reason"], "CELL_MISMATCH")


class AbstainTraceTests(unittest.TestCase):
    def test_coverage(self):
        results = [{"status": "consistent"}, {"status": "insufficient_evidence", "reason": "MISSING_POINT"},
                   {"status": "not_comparable", "reasons": ["RATE_MISMATCH"]}]
        cov = abstain_v3.coverage(results)
        self.assertEqual(cov["total"], 3)
        self.assertEqual(cov["byStatus"]["consistent"], 1)
        self.assertIn("MISSING_POINT", cov["abstainReasons"])

    def test_abstain_unknown_reason(self):
        with self.assertRaises(ValueError):
            abstain_v3.abstain("NOPE")

    def test_trace_fields(self):
        rec = load("valid_trajectory.json")
        res = fade_v3.evaluate(rec, claim_for(rec, 20.0))
        tr = trace_v3.build(res, rec, claim_for(rec, 20.0))
        self.assertEqual(tr["ruleId"], "V3.2-fade")
        self.assertEqual(tr["policyId"], policy.load_policy()["policyId"])
        self.assertEqual(tr["definitions"]["definitionId"], "DEC-V3-002")
        self.assertEqual(tr["evidence"]["sha256"], rec["evidence"]["sha256"])
        self.assertTrue(tr["traceId"].startswith("TR3-"))


if __name__ == "__main__":
    unittest.main()
