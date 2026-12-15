from order_calculator import calculate_total


def test_empty_cart():
    assert calculate_total([], False) == 0.0
    assert calculate_total([], True) == 0.0


def test_no_discounts():
    assert calculate_total([200.0, 300.0], False) == 500.0


def test_boundary_1000_discount():
    assert calculate_total([600.0, 400.0], False) == 900.0


def test_above_1000_discount():
    assert calculate_total([1000.0, 500.0], False) == 1350.0


def test_vip_only_discount():
    assert calculate_total([200.0, 300.0], True) == 475.0


def test_combined_discounts():
    assert calculate_total([1000.0, 1000.0], True) == 1710.0
    