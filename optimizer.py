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