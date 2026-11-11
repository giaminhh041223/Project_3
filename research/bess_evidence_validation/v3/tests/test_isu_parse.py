"""Regression: ISU RPT arrays store a missing RPT as `[]`; the parser must not stop there."""

from __future__ import annotations

import unittest

from v3.analysis.summarize_isu_rpt import head_capacity

# Shape of the real files: a JSON document double-encoded as a JSON string.
HEAD = rb'"{\"capacity_discharge_C_5\": [0.28, 0.27, [], 0.25], \"capacity_discharge_C_2\": [0.26, [], 0.24, 0.23], \"QV\": [[1, 2]'


class IsuParse(unittest.TestCase):
    def test_missing_slot_is_none_and_array_is_not_truncated(self):
        self.assertEqual(head_capacity(HEAD), [0.28, 0.27, None, 0.25])

    def test_other_key(self):
        self.assertEqual(head_capacity(HEAD, "capacity_discharge_C_2"), [0.26, None, 0.24, 0.23])

    def test_absent_key_or_unclosed_array(self):
        self.assertEqual(head_capacity(b'{"other": [1, 2]}'), [])
        self.assertEqual(head_capacity(rb'"{\"capacity_discharge_C_5\": [0.28, 0.27'), [])


if __name__ == "__main__":
    unittest.main()
