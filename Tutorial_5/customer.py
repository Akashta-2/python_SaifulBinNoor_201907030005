"""Collect and validate customer order information."""
import math

DELIVERY_FEE = 5.00


def get_customer():
    print("=== Customer Information ===")
    while True:
        name = input("Customer Name: ").strip()
        if name:
            break
        print("Enter a customer name.")
    while True:
        food = input("Food Ordered (Cake/Muffin): ").strip().title()
        if food in ("Cake", "Muffin"):
            break
        print("Choose Cake or Muffin.")
    while True:
        try:
            quantity = int(input("Quantity: "))
            if quantity > 0:
                break
        except ValueError:
            pass
        print("Enter a positive whole-number quantity.")
    while True:
        try:
            price = float(input("Price per Item (RM): "))
            if math.isfinite(price) and price > 0:
                break
        except ValueError:
            pass
        print("Enter a positive finite price.")
    while True:
        delivery = input("Delivery (Y/N): ").strip().upper()
        if delivery in ("Y", "N"):
            break
        print("Enter Y or N.")
    if delivery == "Y":
        delivery_charges = DELIVERY_FEE
    else:
        delivery_charges = 0.00
    return name, food, quantity, price, delivery_charges
