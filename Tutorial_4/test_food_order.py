"""Normal orders, invalid values, and type checks for FoodExpress."""
import pytest
from food_order import calculate_total


@pytest.mark.parametrize("price,quantity,expected", [(10, 2, 20), (10, 3, 30), (20, 5, 100), (5, 2, 10), (2.5, 3, 7.5)])
def test_valid_orders(price, quantity, expected):
    assert calculate_total(price, quantity) == expected


@pytest.mark.parametrize("price", [0, -1, float("nan"), float("inf"), "ten", True])
def test_invalid_price(price):
    assert calculate_total(price, 2) == "invalid price"


@pytest.mark.parametrize("quantity", [0, -1, 1.5, "two", True])
def test_invalid_quantity(quantity):
    assert calculate_total(10, quantity) == "invalid quantity"
