"""Fetch electricity prices and convert SEK/kWh to öre/kWh."""

import json
from urllib.request import Request, urlopen
from datetime import date

BASE_URL = "https://www.elprisetjustnu.se/api/v1/prices"
VALID_AREAS = {"SE1", "SE2", "SE3", "SE4"}

def build_price_url(
    target_date: date,
    area: str
) -> str:

    # Validate electricity area
    area = area.strip().upper()
    if area not in VALID_AREAS:
        raise ValueError(
            f"Invalid electricity area: {area!r}. Expected areas: {sorted(VALID_AREAS)}"
        )

    # Format date
    year = target_date.year
    month_day = target_date.strftime("%m-%d")  # t.ex. "12-23"

    # Build URL
    url = f"{BASE_URL}/{year}/{month_day}_{area}.json"

    # Return URL
    return url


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
