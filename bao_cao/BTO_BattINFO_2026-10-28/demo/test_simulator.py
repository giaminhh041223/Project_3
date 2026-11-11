"""Meaningful fairness, mutation and independent plant-balance tests (unittest)."""
import copy
import json
import math
import unittest
from pathlib import Path

import simulator as sim


class SemanticExperimentTests(unittest.TestCase):
    def one_active_rack(self):
        return [{"id": f"rack{i+1}", "eligible": i == 0, "energy_kwh": 20.0,
                 "max_power_kw": 8.0, "temperature_c": 27.0} for i in range(4)]

    def test_optimizer_constant_price_expected_stay_at_initial_soc(self):
        # Independent expected value: with positive losses and throughput cost,
        # any round trip strictly raises cost at a fixed positive price.
        demand = [{"load_kw": 20.0, "pv_kw": 0.0, "price_usd_kwh": 0.2}] * 2
        req, plan = sim.plan_dispatch(self.one_active_rack(), demand)
        self.assertEqual(req, [[0.0] * 4, [0.0] * 4])
        self.assertAlmostEqual(plan["objective_usd"], 2.0, places=10)

    def test_optimizer_two_step_arbitrage_hand_calculation(self):
        # One 20-kWh rack, max8 kW, dt1/4h, eta0.95. Grid SOC2%=0.4kWh.
        # Max feasible stored energy gain floor(8*.25*.95/.4)*.4=1.6kWh.
        # Reduced cost per stored kWh is negative at prices0.10/0.31,
        # so the optimum charges exactly1.6, then returns it at the high price.
        demand = [{"load_kw": 20.0, "pv_kw": 0.0, "price_usd_kwh": p} for p in [0.1, 0.31]]
        req, plan = sim.plan_dispatch(self.one_active_rack(), demand)
        charge_kw = 1.6 / 0.95 / 0.25
        discharge_kw = 1.6 * 0.95 / 0.25
        expected = ((20 + charge_kw) * 0.1 * 0.25 +
                    (20 - discharge_kw) * 0.31 * 0.25 +
                    (charge_kw + discharge_kw) * 0.25 * 0.025)
        self.assertAlmostEqual(req[0][0], charge_kw, places=10)
        self.assertAlmostEqual(req[1][0], -discharge_kw, places=10)
        self.assertAlmostEqual(plan["objective_usd"], expected, places=10)
        for row in req: self.assertEqual(row[1:], [0.0, 0.0, 0.0])

    def test_strong_baseline_and_rdf_canonical_equality(self):
        for sid, _, _ in sim.SCENARIOS:
            fixture = sim.vendor_fixture(sid)
            a, _ = sim.adapt(fixture, "normalized")
            b, _ = sim.adapt(fixture, "ontology")
            self.assertEqual(a, b, sid)

    def test_unit_representation_invariance(self):
        for mode in ["normalized", "ontology"]:
            a, _ = sim.adapt(sim.vendor_fixture("nominal"), mode)
            b, _ = sim.adapt(sim.vendor_fixture("units"), mode)
            self.assertEqual(a, b)

    def test_nominal_raw_matches_strong(self):
        a, _ = sim.adapt(sim.vendor_fixture("nominal"), "raw")
        b, _ = sim.adapt(sim.vendor_fixture("nominal"), "normalized")
        self.assertEqual(a, b)

    def test_no_energy_from_accumulated_charge(self):
        for mode in ["normalized", "ontology"]:
            cfg, trace = sim.adapt(sim.vendor_fixture("missing"), mode)
            self.assertFalse(cfg[3]["eligible"])
            self.assertEqual(sum(r["eligible"] for r in cfg), 3)
            self.assertTrue(any("sai loại" in x for x in trace[3]["reasons"]))

    def test_provenance_scope_identity_freshness_and_units_mutations(self):
        mutations = [
            ("no-source", {"source": None}),
            ("wrong-subject", {"subject": "another_module"}),
            ("wrong-scope", {"scope": "chamber_air"}),
            ("stale", {"timestamp": sim.NOW - sim.FRESHNESS_SECONDS - 1}),
            ("future", {"timestamp": sim.NOW + 1}),
            ("unsupported-unit", {"unit": "mystery"}),
        ]
        for name, change in mutations:
            for mode in ["normalized", "ontology"]:
                fixture = sim.vendor_fixture("nominal")
                fixture[0]["observations"][2].update(change)
                cfg, _ = sim.adapt(fixture, mode)
                self.assertFalse(cfg[0]["eligible"], (name, mode))

    def test_one_optimizer_and_identical_strong_schedules(self):
        for sid, _, _ in sim.SCENARIOS:
            fixture = sim.vendor_fixture(sid)
            a, _ = sim.adapt(fixture, "normalized")
            b, _ = sim.adapt(fixture, "ontology")
            pa, _ = sim.plan_dispatch(a, sim.profile())
            pb, _ = sim.plan_dispatch(b, sim.profile())
            self.assertEqual(pa, pb, sid)

    def test_independent_oracle_interlocks_and_energy_balance(self):
        """Recompute energy, limits and bus balance without trusting metrics."""
        for sid, _, _ in sim.SCENARIOS:
            fixture = sim.vendor_fixture(sid)
            for mode in ["raw", "normalized", "ontology"]:
                cfg, _ = sim.adapt(fixture, mode)
                req, _ = sim.plan_dispatch(cfg, sim.profile())
                metrics, steps = sim.execute(sid, cfg, req, sim.profile())
                truth = sim.physical_oracle(sid)
                e = [10.0] * 4
                measured_violations = 0
                for s in steps:
                    for i, discharge in enumerate(s["rack_kw"]):
                        # Plant result convention: positive = discharge.
                        e[i] += -discharge * sim.DT / sim.ETA if discharge >= 0 else -discharge * sim.DT * sim.ETA
                        self.assertAlmostEqual(e[i] / 20.0, s["soc"][i], places=10)
                        self.assertLessEqual(abs(discharge), 8.0 + 1e-8)
                        self.assertGreaterEqual(e[i], 2.0 - 1e-8)
                        self.assertLessEqual(e[i], 18.0 + 1e-8)
                        if truth[i]["temperature_c"] > 45:
                            self.assertAlmostEqual(discharge, 0.0)
                    # PV + import + discharge = served load + curtailed PV.
                    lhs = s["pv_kw"] + s["grid_kw"] + sum(s["rack_kw"])
                    rhs = s["load_kw"] - s["unserved_kw"] + s["curtailed_pv_kw"]
                    self.assertAlmostEqual(lhs, rhs, places=8)
                self.assertEqual(metrics["physical_constraint_violations"], measured_violations)
                if sid == "scope" and mode == "raw":
                    self.assertGreater(metrics["attempted_constraint_violations"], 0)
                if mode != "raw":
                    self.assertLess(metrics["terminal_soc_error_max"], 1e-8)

    def test_saved_results_have_no_fabricated_strong_advantage(self):
        data = json.loads((sim.HERE / "results.json").read_text(encoding="utf-8"))
        for scenario in data["scenarios"]:
            a = scenario["modes"]["normalized"]
            b = scenario["modes"]["ontology"]
            self.assertEqual(a["steps"], b["steps"])
            for key in a["metrics"]:
                if key not in ("adapter_median_ms", "planner_ms"):
                    self.assertEqual(a["metrics"][key], b["metrics"][key], (scenario["id"], key))


if __name__ == "__main__":
    unittest.main(verbosity=2)
