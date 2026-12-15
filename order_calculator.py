def calculate_total(prices: list[float], is_vip: bool) -> float:
    """Calculate total order price with bulk and VIP discounts."""
    if not prices:
        return 0.0

    total = sum(prices)

    if total >= 1000.0:
        total *= 0.90

    if is_vip:
        total *= 0.95

    return round(total, 2)
