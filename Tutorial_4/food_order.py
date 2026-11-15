"""Validate an order before multiplying price by quantity."""
import math


def calculate_total(price, quantity):
    if isinstance(price, bool) or not isinstance(price, (int, float)):
        return "invalid price"
    if not math.isfinite(price) or price <= 0:
        return "invalid price"
    if type(quantity) is not int or quantity <= 0:
        return "invalid quantity"
    total = price * quantity
    if not math.isfinite(total):
        return "invalid price"
    return total
