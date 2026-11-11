"""Tests for V2.1/V2.2: trajectory model + stage model + fixtures."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from v3.model import stage, trajectory

FIX = Path(__file__).resolve().parents[1] / "fixtures" / "stage"


def load(name: str) -> dict:
    return json.loads((FIX / name).read_text(encoding="utf-8"))


class TrajectoryTests(unittest.TestCase):
    def test_valid_record_passes(self):
        rec = trajectory.validate_record(load("valid_trajectory.json"))
        self.assertEqual(rec["subjectLevel"], "cell")

    def test_missing_reference_is_schema_error(self):
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_record(load("invalid_missing_reference.json"))
        self.assertEqual(ctx.exception.code, "SCHEMA")

    def test_soh_mismatch_detected(self):
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_record(load("invalid_soh_mismatch.json"))
        self.assertEqual(ctx.exception.code, "SOH_MISMATCH")

    def test_knee_mechanism_rejected(self):
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_record(load("invalid_knee_mechanism.json"))
        self.assertEqual(ctx.exception.code, "SCHEMA")

    def test_pack_level_rejected(self):
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_record(load("invalid_pack_level.json"))
        self.assertEqual(ctx.exception.code, "SCHEMA")

    def test_reference_must_be_first_points(self):
        rec = load("valid_trajectory.json")
        rec["referenceCycle"] = {"method": "mean-3-cycles", "indexes": [425, 450, 475], "value": 1.0}
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_record(rec)
        self.assertEqual(ctx.exception.code, "REFERENCE_NOT_FIRST")

    def test_build_reference_matches_fixture(self):
        rec = load("valid_trajectory.json")
        built = trajectory.build_reference(rec["points"])
        self.assertEqual(built["indexes"], [1, 2, 3])
        self.assertAlmostEqual(built["value"], rec["referenceCycle"]["value"], places=9)

    def test_soh_d2_and_d1(self):
        self.assertAlmostEqual(trajectory.soh(1.0, 1.1, "D2"), 1.0 / 1.1)
        self.assertAlmostEqual(trajectory.soh(1.1, None, "D1"), 1.0)
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.soh(1.0, None, "D2")
        self.assertEqual(ctx.exception.code, "REFERENCE_REQUIRED")


class StageTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(stage.classify_stage(0.9001), "BOL")
        self.assertEqual(stage.classify_stage(0.90), "MOL")
        self.assertEqual(stage.classify_stage(0.80), "MOL")
        self.assertEqual(stage.classify_stage(0.7999), "EOL")

    def test_stage_at_cycle(self):
        rec = load("valid_trajectory.json")
        self.assertEqual(stage.stage_at(rec["points"], 400)["stage"], "BOL")
        self.assertEqual(stage.stage_at(rec["points"], 476)["stage"], "EOL")
        cp = load("valid_checkpoint_trajectory.json")
        self.assertEqual(stage.stage_at(cp["points"], 1, kind="checkpoint")["stage"], "BOL")
        with self.assertRaises(stage.StageError) as ctx:
            stage.stage_at(rec["points"], 401)
        self.assertEqual(ctx.exception.code, "CYCLE_NOT_IN_TRAJECTORY")

    def test_knee_flag_has_no_mechanism(self):
        rec = load("valid_trajectory.json")
        flag = stage.knee_flag(rec["points"])
        self.assertIsNone(flag["mechanism"])
        self.assertIn("method", flag)
        self.assertIn("ratioThreshold", flag["params"])

    def test_cycle_life_input_forbidden(self):
        with self.assertRaises(stage.StageError) as ctx:
            stage.guard_inputs({"cycle_life": 477})
        self.assertEqual(ctx.exception.code, "STAGE_INPUT_FORBIDDEN")


class ClaimTests(unittest.TestCase):
    def test_valid_claim(self):
        rec = trajectory.validate_record(load("valid_trajectory.json"))
        claim = trajectory.validate_claim(load("valid_claim.json"), rec)
        self.assertEqual(claim["stageAtCycle"]["stage"], "BOL")

    def test_window_out_of_range(self):
        rec = trajectory.validate_record(load("valid_trajectory.json"))
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_claim(load("invalid_claim_window.json"), rec)
        self.assertEqual(ctx.exception.code, "WINDOW_OUT_OF_RANGE")


if __name__ == "__main__":
    unittest.main()

class CheckpointTests(unittest.TestCase):
    def test_valid_checkpoint_passes(self):
        rec = trajectory.validate_record(load("valid_checkpoint_trajectory.json"))
        self.assertEqual(rec["trajectoryKind"], "checkpoint")
        self.assertEqual(len(rec["points"]), 78)

    def test_checkpoint_requires_amendment(self):
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_record(load("invalid_checkpoint_no_amendment.json"))
        self.assertEqual(ctx.exception.code, "AMENDMENT_MISSING")

    def test_checkpoint_wrong_method(self):
        rec = load("valid_checkpoint_trajectory.json")
        rec["referenceCycle"]["method"] = "mean-3-cycles"
        with self.assertRaises(trajectory.TrajectoryError) as ctx:
            trajectory.validate_record(rec)
        self.assertEqual(ctx.exception.code, "REFERENCE_METHOD")

    def test_build_reference_checkpoint(self):
        rec = load("valid_checkpoint_trajectory.json")
        built = trajectory.build_reference(rec["points"], kind="checkpoint")
        self.assertEqual(built["indexes"], [1])
        self.assertAlmostEqual(built["value"], rec["referenceCycle"]["value"], places=9)

