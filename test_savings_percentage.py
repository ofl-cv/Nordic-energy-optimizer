import unittest
from optimizer import calculate_savings_percentage


class TestSavings(unittest.TestCase):
    def test_normal_savings(self):
        immediate_cost = 29.60
        optimal_cost = 21.7

        result = calculate_savings_percentage(immediate_cost, optimal_cost)

        self.assertAlmostEqual(result, 26.69, places=2)
       

    def test_half_price(self):
        immediate_cost = 100
        optimal_cost = 50

        result = calculate_savings_percentage(immediate_cost, optimal_cost)

        self.assertAlmostEqual(result, 50, places=2)

    def test_identical_costs(self):
        immediate_cost = 100
        optimal_cost = 100

        result = calculate_savings_percentage(immediate_cost, optimal_cost)

        self.assertAlmostEqual(result, 0, places=2)

    def test_zero_cost(self):
        immediate_cost = 0
        optimal_cost = 0

        result = calculate_savings_percentage(immediate_cost, optimal_cost)

        self.assertIsNone(result)

    def test_negative_cost(self):
        immediate_cost = -2
        optimal_cost = -5

        result = calculate_savings_percentage(immediate_cost, optimal_cost)

        self.assertIsNone(result) 

