"""W2.1 tests: CellModel/CellInstance separation."""

from __future__ import annotations

import unittest

from v2.model.entity import CellInstance, CellModel, assert_not_same_entity, link_instance


class EntityTests(unittest.TestCase):
    def setUp(self):
        self.model = CellModel(
            model_id="CM-1",
            manufacturer="Example Manufacturer",
            part_number="PART-001",
            chemistry="Li-ion",
            form_factor="pouch",
            nominal_capacity_ah=0.74,
            nominal_voltage_v=3.7,
            source_evidence=("EV-TEST-1",),
        )
        self.instance = CellInstance(
            instance_id="CI-1",
            cell_model_id="CM-1",
            serial="SER-1",
            source_evidence=("EV-TEST-1",),
        )

    def test_model_and_instance_are_distinct(self):
        self.assertNotIsInstance(self.model, CellInstance)
        self.assertNotIsInstance(self.instance, CellModel)
        self.assertEqual(self.model.entity_kind, "model")
        self.assertEqual(self.instance.entity_kind, "instance")
        self.assertEqual(self.instance.level, "cell")
        self.assertNotIn("entityLevel", self.model.to_dict())
        assert_not_same_entity(self.model, self.instance)

    def test_link_pass(self):
        self.assertIs(link_instance(self.instance, self.model), self.instance)

    def test_link_mismatch(self):
        other = CellModel(model_id="CM-2", manufacturer="X", part_number="Y")
        with self.assertRaises(ValueError):
            link_instance(self.instance, other)

    def test_same_identifier_rejected_in_constructor(self):
        with self.assertRaises(ValueError):
            CellInstance(instance_id="CM-1", cell_model_id="CM-1")
        instance = CellInstance(instance_id="OTHER", cell_model_id="CM-1")
        with self.assertRaises(ValueError):
            assert_not_same_entity(self.model, CellInstance(instance_id="CM-1", cell_model_id="OTHER"))

    def test_invalid_form_factor(self):
        with self.assertRaises(ValueError):
            CellModel(model_id="CM-3", manufacturer="X", part_number="Y", form_factor="bag")

    def test_negative_or_zero_values(self):
        for value in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                CellModel(model_id="CM-4", manufacturer="X", part_number="Y", nominal_capacity_ah=value)
            with self.assertRaises(ValueError):
                CellModel(model_id="CM-5", manufacturer="X", part_number="Y", nominal_voltage_v=value)

    def test_empty_identifiers(self):
        for value in ("", "   ", "CM-1 "):
            with self.assertRaises(ValueError):
                CellModel(model_id=value, manufacturer="X", part_number="Y")
            with self.assertRaises(ValueError):
                CellInstance(instance_id=value, cell_model_id="CM-1")

    def test_type_check_helper(self):
        with self.assertRaises(TypeError):
            assert_not_same_entity("CM-1", self.instance)


if __name__ == "__main__":
    unittest.main()
