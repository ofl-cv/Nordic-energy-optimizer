def charging_plan(
    prices: list[float],
    needed_kwh: float,
    max_kw: float
) -> list[float]:

    if needed_kwh > max_kw * len(prices):
        raise ValueError("Not enough time to charge the requested energy")
    
    plan = [0] * len(prices)
    remaining_kwh = needed_kwh

    sorted_prices = sorted(enumerate(prices), key=lambda x: x[1])

    for index, _ in sorted_prices:

        # Check if charging is complete
        if remaining_kwh == 0:
            break

        # Determine how much energy to charge
        charge = min(max_kw, remaining_kwh)

        # Update the charging plan
        plan[index] = charge

        # Update remaining energy
        remaining_kwh -= charge

    return plan

def calculate_cost(
        prices: list[float],
        plan: list[float]
        ) -> float:

    if len(prices) != len(plan):
        raise ValueError ("Prices and plan must have the same length")

    total_cost = 0

    for price, charge_plan in zip(prices, plan):
        cost = (price * charge_plan)/100
        total_cost += cost

    return total_cost

    prices = [120, 40, 90, 30, 70]
    needed_kwh = 40
    max_kw = 11

def immediate_charging_plan(
    prices: list[float],
    needed_kwh: float,
    max_kw: float
) -> list[float]:

    if needed_kwh > max_kw * len(prices):
        raise ValueError("Not enough time to charge the requested energy")

    plan = [0] * len(prices)
    remaining_kwh = needed_kwh

    for index in range(len(prices)):

        if remaining_kwh == 0:
            break

        charge = min(max_kw, remaining_kwh)

        plan[index] = charge

        remaining_kwh -= charge

    return plan

if __name__ == "__main__":
    prices = [120, 40, 90, 30, 70]

    plan = charging_plan(prices, 40, 11)
    cost = calculate_cost(prices, plan)

    print(plan)
    print(f"Total charging cost: {cost:.2f} SEK")