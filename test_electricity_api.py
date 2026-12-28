import unittest
from datetime import date
from electricity_api import build_price_url


class TestBuildPriceUrl(unittest.TestCase):

    def test_normal_date(self):
        target_date = date(2026, 12, 18)
        area = "SE2"

        result = build_price_url(target_date, area)

        self.assertEqual(
            result,
            "https://www.elprisetjustnu.se/api/v1/prices/2026/12-18_SE2.json"
        )

    def test_leading_zeroes(self):
        target_date = date(2026, 1, 5)
        area = "SE4"

        result = build_price_url(target_date, area)

        self.assertEqual(
            result,
            "https://www.elprisetjustnu.se/api/v1/prices/2026/01-05_SE4.json"
        )

    def test_lowercase_area(self):
        target_date = date(2026, 12, 18)
        area = "se2"

        result = build_price_url(target_date, area)

        self.assertEqual(
            result,
            "https://www.elprisetjustnu.se/api/v1/prices/2026/12-18_SE2.json"
        )


    def test_whitespace_area(self):
        target_date = date(2026, 12, 18)
        area = " SE3 "

        result = build_price_url(target_date, area)

        self.assertEqual(
            result,
            "https://www.elprisetjustnu.se/api/v1/prices/2026/12-18_SE3.json"
        )

    def test_invalid_area(self):
        target_date = date(2026, 12, 18)
        area = "SE5"

        with self.assertRaises(ValueError):
            build_price_url(target_date, area)


    def test_empty_area(self):
        target_date = date(2026, 12, 18)
        area = ""

        with self.assertRaises(ValueError):
            build_price_url(target_date, area)

    def test_leap_year(self):
        target_date = date(2028, 2, 29)
        area = "SE1"

        result = build_price_url(target_date, area)

        self.assertEqual(
            result,
            "https://www.elprisetjustnu.se/api/v1/prices/2028/02-29_SE1.json"
        )

    