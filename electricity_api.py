import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

url = "https://www.elprisetjustnu.se/api/v1/prices/2026/12-18_SE2.json"

headers = {
    "User-Agent": "NordicEnergyOptimizer/1.0",
    "Accept": "application/json"
}

def extract_prices(data: list[dict]) -> list[float]:
    price_ore = []

    for item in data:
        price = item["SEK_per_kWh"]
        price_ore.append(price * 100)

    return price_ore

request = Request(url, headers=headers)

try:
    with urlopen(request, timeout=10) as response:
        data = json.load(response)

        prices = extract_prices(data)

        print(prices)
        print(f"Number of prices: {len(prices)}")
        print(f"Minimum price: {min(prices):.2f} öre/kWh")
        print(f"Maximum price: {max(prices):.2f} öre/kWh")
        print(f"Average price: {sum(prices) / len(prices):.2f} öre/kWh")

except HTTPError as error:
    print(f"HTTP error: {error.code}")
    print(error.read(500).decode("utf-8", errors="replace"))