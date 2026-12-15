"""Boundary tests for one-hour charging intervals.

Place alongside optimizer.py and test_optimizer.py.
Run all tests with python3 -m unittest -v.
"""

import unittest

from optimizer import charging_plan


class TestChargingLimits(unittest.TestCase):
    def test_exact_capacity_is_possible(self):
        # Two hours at 11 kW can deliver exactly 22 kWh.
        self.assertEqual(charging_plan([10, 20], 22, 11), [11, 11])

    def test_no_hours_with_positive_demand(self):
        # With no available hours, even 1 kWh is impossible.
        with self.assertRaises(ValueError):
            charging_plan([], 1, 11)


if __name__ == "__main__":
    unittest.main(verbosity=2)
