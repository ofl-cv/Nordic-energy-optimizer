"""Fetch electricity prices and convert SEK/kWh to öre/kWh."""

import json
from urllib.request import Request, urlopen


def extract_prices(data: list[dict]) -> list[float]:
    prices_ore = []

    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Expected one object per price interval.")
        price = item.get("SEK_per_kWh")
        if type(price) not in (int, float):
            raise ValueError("Missing or invalid SEK_per_kWh.")
        prices_ore.append(price * 100)

    return prices_ore


def fetch_prices(url: str) -> list[float]:
    headers = {
        "User-Agent": "NordicEnergyOptimizer/1.0",
        "Accept": "application/json",
    }
    request = Request(url, headers=headers)

    with urlopen(request, timeout=10) as response:
        data = json.load(response)

    if not isinstance(data, list) or not data:
        raise ValueError("Expected a non-empty list of electricity prices.")

    return extract_prices(data)
