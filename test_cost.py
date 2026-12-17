import unittest
from optimizer import calculate_cost


class TestCalculateCost(unittest.TestCase):

    def test_multiple_hours(self):
        prices = [120, 40, 90, 30, 70]
        plan = [0, 11, 7, 11, 11]

        self.assertAlmostEqual(
            calculate_cost(prices, plan), 21.70
        )

    def test_single_hour(self):
        prices = [100]
        plan = [10]

        self.assertAlmostEqual(
            calculate_cost(prices, plan), 10
        )

    def test_zero_charging(self):
        prices = [500, 100]
        plan = [0, 0]

        self.assertAlmostEqual(
            calculate_cost(prices, plan), 0
        )

    def test_error(self):
        prices = [0, 50, 100]
        plan = [10, 20]

        with self.assertRaises(ValueError):
            calculate_cost(prices, plan)

    def test_negative_prices(self):
        prices = [-50]
        plan = [10]

        self.assertAlmostEqual(
            calculate_cost(prices, plan), -5
        )
    
    def test_decimal_price(self):
        prices = [12.5]
        plan = [10]

        self.assertAlmostEqual(
            calculate_cost(prices, plan), 1.25
        )
