import unittest
from optimizer import immediate_charging_plan

class TestImmidiateCharging(unittest.TestCase):


    def test_normal_charging(self):
        prices = [120, 40, 90, 30, 70]
        needed_kwh = 40
        max_kw = 11

        self.assertEqual(
            immediate_charging_plan(prices, needed_kwh, max_kw), [11, 11, 11, 7, 0]
        )

    def test_fully_charge(self):
        prices = [50, 100]
        needed_kwh = 0
        max_kw = 11

        self.assertEqual(
            immediate_charging_plan(prices, needed_kwh, max_kw), [0, 0]
        )

    def test_exact_capacity(self):
        prices = [50, 100]
        needed_kwh = 22
        max_kw = 11

        self.assertEqual(
            immediate_charging_plan(prices, needed_kwh, max_kw), [11, 11]
        )

    def test_insufficient_time(self):
        prices = [50, 100]
        needed_kwh = 23
        max_kw = 11

        with self.assertRaises(ValueError):
            immediate_charging_plan(prices, needed_kwh, max_kw)

    def test_empty_prices(self):
        prices = []
        needed_kwh = 10
        max_kw = 11

        with self.assertRaises(ValueError):
            immediate_charging_plan(prices, needed_kwh, max_kw)

    def test_expensive_first_hour(self):
        prices = [500, 10, 5]
        needed_kwh = 13
        max_kw = 11

        self.assertEqual(
            immediate_charging_plan(prices, needed_kwh, max_kw), [11, 2, 0]
        )

