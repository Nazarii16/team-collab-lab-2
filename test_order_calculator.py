import pytest
from order_calculator import calculate_total


def test_empty_list():
    assert calculate_total([], False) == 0.0
    assert calculate_total([], True) == 0.0


def test_no_discount():
    assert calculate_total([200.0, 300.0], False) == 500.0


def test_boundary_1000_discount():
    assert calculate_total([500.0, 500.0], False) == 900.0


def test_above_1000_discount():
    assert calculate_total([1000.0, 500.0], False) == 1350.0


def test_vip_only():
    assert calculate_total([200.0, 300.0], True) == 475.0


def test_combined_1000_and_vip():
    assert calculate_total([500.0, 500.0], True) == 855.0


def test_rounding():
    assert calculate_total([333.33], True) == 316.66