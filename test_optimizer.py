"""Tests for the first version of Nordic Energy Optimizer.

Save this file next to optimizer.py and run: python -m unittest -v

charging_plan(prices, needed_kwh, max_kw) returns a list of kWh in time
order. Each price (öre/kWh) applies for one hour. Charge exactly the
requested amount, assuming no losses. Prefer earlier hours for equal
prices. Raise ValueError if there is too little time.
"""

import unittest

from optimizer import charging_plan


class TestChargingPlan(unittest.TestCase):
    def test_01_use_cheapest_hour(self):
        self.assertEqual(charging_plan([80, 20, 50], 6, 11), [0, 6, 0])

    def test_02_split_across_hours(self):
        self.assertEqual(charging_plan([30, 80, -5], 10, 7), [3, 0, 7])

    def test_03_plan_for_40_kwh(self):
        prices = [120, 40, 90, 30, 70]
        self.assertEqual(charging_plan(prices, 40, 11), [0, 11, 7, 11, 11])

    def test_04_prefer_earlier_hour_when_prices_match(self):
        self.assertEqual(charging_plan([50, 20, 20], 8, 6), [0, 6, 2])

    def test_05_no_charge_needed(self):
        self.assertEqual(charging_plan([-10, 25], 0, 11), [0, 0])

    def test_06_insufficient_time(self):
        with self.assertRaises(ValueError):
            charging_plan([10, 20], 23, 11)


if __name__ == "__main__":
    unittest.main(verbosity=2)
