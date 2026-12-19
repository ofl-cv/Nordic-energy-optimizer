import unittest
from optimizer import charging_plan

class TestChargingIntervals(unittest.TestCase):

    def test_quarter_hour(self):
        prices = [100, 50, 25, 75]
        needed_kwh = 5.5
        max_kw = 11
        interval_minutes = 15

        plan = charging_plan(prices, needed_kwh, max_kw, interval_minutes)

        self.assertEqual(plan, [0, 2.75, 2.75, 0])

    def test_half_hour(self):
        prices = [100, 50]
        needed_kwh = 5.5
        max_kw = 11
        interval_minutes = 30

        plan = charging_plan(prices, needed_kwh, max_kw, interval_minutes)

        self.assertEqual(plan, [0, 5.5])

    def test_lower_power(self):
        prices = [100, 50]
        needed_kwh = 3.5
        max_kw = 7
        interval_minutes = 15

        plan = charging_plan(prices, needed_kwh, max_kw, interval_minutes)

        self.assertEqual(plan, [1.75, 1.75])

    def test_insufficient_time(self):
        prices = [100, 50]
        needed_kwh = 6
        max_kw = 11
        interval_minutes = 15

        with self.assertRaisesRegex(
            ValueError, "Not enough time to charge the requested energy"
        ):
            charging_plan(prices, needed_kwh, max_kw, interval_minutes)

    def test_zero_interval(self):
        prices = [100, 50]
        needed_kwh = 5
        max_kw = 11
        interval_minutes = 0

        with self.assertRaisesRegex(
            ValueError, "Interval must be greater than zero"
        ):
            charging_plan(prices, needed_kwh, max_kw, interval_minutes)

    def test_negative_interval(self):
        prices = [100, 50]
        needed_kwh = 6
        max_kw = 11
        interval_minutes = -15

        with self.assertRaisesRegex(
            ValueError, "Interval must be greater than zero"
        ):
            charging_plan(
                prices, needed_kwh, max_kw, interval_minutes
            )

