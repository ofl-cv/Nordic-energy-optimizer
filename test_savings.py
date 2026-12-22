import unittest
from optimizer import calculate_savings

class TestSavings(unittest.TestCase):
    def test_normal_savings(self):
        prices = [120, 40, 90, 30, 70]
        needed_kwh = 40
        max_kw = 11

        self.assertAlmostEqual(
            calculate_savings(prices, needed_kwh, max_kw), 7.90
        )

    def test_high_saving(self):
        prices = [200, 50]
        needed_kwh = 10
        max_kw = 10

        self.assertAlmostEqual(
            calculate_savings(prices, needed_kwh, max_kw), 15.00
        )

    def test_identical_prices(self):
        prices = [50, 50 , 50]
        needed_kwh = 20
        max_kw = 10

        self.assertAlmostEqual(
            calculate_savings(prices, needed_kwh, max_kw), 0.00
        )

    def test_zero_charging(self):
        prices = [100, 200]
        needed_kwh = 0
        max_kw = 11

        self.assertAlmostEqual(
            calculate_savings(prices, needed_kwh, max_kw), 0.00
        )

    def test_insufficient_time(self):
        prices = [100, 200]
        needed_kwh = 23
        max_kw = 11

        with self.assertRaises(ValueError):
            calculate_savings(prices, needed_kwh, max_kw)

    def test_quarter_hour_savings(self):
        prices = [100, 50, 25, 75]

        result = calculate_savings(
            prices,
            needed_kwh=5.5,
            max_kw=11,
            interval_minutes=15
        )

        self.assertAlmostEqual(result, 2.0625)

