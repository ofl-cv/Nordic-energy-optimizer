def _build_charging_plan(
    prices: list[float],
    needed_kwh: float,
    max_kw: float,
    interval_minutes: int,
    optimize: bool
) -> list[float]:

    if interval_minutes <= 0:
        raise ValueError("Interval must be greater than zero")

    interval_hours = interval_minutes / 60
    max_kwh_per_interval = max_kw * interval_hours

    if needed_kwh > max_kwh_per_interval * len(prices):
        raise ValueError("Not enough time to charge the requested energy")

    plan = [0] * len(prices)
    remaining_kwh = needed_kwh

    if optimize:
        order = sorted(range(len(prices)), key=lambda i: prices[i])
    else:
        order = range(len(prices))

    for index in order:

        # Check if charging is complete
        if remaining_kwh == 0:
            break

        # Determine how much energy to charge
        charge = min(max_kwh_per_interval, remaining_kwh)

        # Update the charging plan
        plan[index] = charge

        # Update remaining energy
        remaining_kwh -= charge

    return plan

def charging_plan(
    prices: list[float],
    needed_kwh: float,
    max_kw: float,
    interval_minutes: int = 60
) -> list[float]:

    return _build_charging_plan(
        prices,
        needed_kwh,
        max_kw,
        interval_minutes,
        optimize=True
    )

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

def calculate_savings(
    prices: list[float],
    needed_kwh: float,
    max_kw: float
) -> float:

    # Generate charging plans
    immediate_plan = immediate_charging_plan(prices, needed_kwh, max_kw)
    optimal_plan = charging_plan(prices, needed_kwh, max_kw)

    # Calculate charging costs
    immediate_cost = calculate_cost(prices, immediate_plan)
    optimal_cost = calculate_cost(prices, optimal_plan)

    # Calculate savings
    savings = immediate_cost - optimal_cost

    return savings

def calculate_savings_percentage(
    immediate_cost: float,
    optimal_cost: float
) -> float | None:

    if immediate_cost <= 0:
        return None
    
    percentage = ((immediate_cost - optimal_cost)/immediate_cost)*100

    return percentage

if __name__ == "__main__":
    prices = [120, 40, 90, 30, 70]

    print(_build_charging_plan(prices, 40, 11, 60, True))
    print(_build_charging_plan(prices, 40, 11, 60, False))

    plan = charging_plan(prices, 40, 11)
    cost = calculate_cost(prices, plan)

    print(plan)
    print(f"Total charging cost: {cost:.2f} SEK")