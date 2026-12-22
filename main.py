"""Compare immediate and optimized charging for one day in SE2."""

from urllib.error import HTTPError, URLError

from electricity_api import fetch_prices
from optimizer import (
    calculate_cost,
    calculate_savings_percentage,
    charging_plan,
    immediate_charging_plan,
)


def main() -> None:
    area = "SE2"
    date = "2026-12-18"
    url = f"https://www.elprisetjustnu.se/api/v1/prices/{date[:4]}/{date[5:]}_{area}.json"
    needed_kwh = 40
    max_kw = 11
    interval_minutes = 15

    try:
        prices = fetch_prices(url)
        immediate_plan = immediate_charging_plan(
            prices, needed_kwh, max_kw, interval_minutes
        )
        optimal_plan = charging_plan(
            prices, needed_kwh, max_kw, interval_minutes
        )
        immediate_cost = calculate_cost(prices, immediate_plan)
        optimal_cost = calculate_cost(prices, optimal_plan)
    except HTTPError as error:
        print(f"HTTP error: {error.code}")
        return
    except URLError as error:
        print(f"Connection error: {error.reason}")
        return
    except TimeoutError:
        print("The request timed out.")
        return
    except ValueError as error:
        print(f"Invalid data: {error}")
        return

    savings = immediate_cost - optimal_cost
    percentage = calculate_savings_percentage(immediate_cost, optimal_cost)

    print(f"Nordic Energy Optimizer | {area} | {date}")
    print(f"Price intervals: {len(prices)} x {interval_minutes} minutes")
    print(f"Energy needed: {needed_kwh:.2f} kWh")
    print(f"Maximum power: {max_kw:.2f} kW")
    print(f"Minimum price: {min(prices):.2f} öre/kWh")
    print(f"Maximum price: {max(prices):.2f} öre/kWh")
    print(f"Average price: {sum(prices) / len(prices):.2f} öre/kWh")
    print(f"Immediate charging: {immediate_cost:.2f} SEK")
    print(f"Optimized charging: {optimal_cost:.2f} SEK")
    print(f"Savings: {savings:.2f} SEK")

    if percentage is None:
        print("Percentage saved: N/A")
    else:
        print(f"Percentage saved: {percentage:.2f}%")


if __name__ == "__main__":
    main()
