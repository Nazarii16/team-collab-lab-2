def calculate_total(prices: list[float], is_vip: bool) -> float:
    """Calculate order total with 10% discount for >= 1000.0 and 5% VIP discount."""
    if not prices:
        return 0.0

    total = sum(prices)

    if total >= 1000.0:
        total *= 0.90

    if is_vip:
        total *= 0.95

    return round(total, 2)
