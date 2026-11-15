# Tutorial 5 — Food delivery receipt generator

## Purpose
Collect a customer's order and print the subtotal, 5% service charge, delivery charge, and final total.

## Tech stack and modules
Python 3 and its standard library. No GUI or third-party package is needed to run the app.
- `customer.py`: collect and validate input; return the five order values.
- `receipt.py`: calculate charges and display the receipt.
- `main.py`: connect the two modules.

## How to use
From the repository root:
```bash
python3 Tutorial_5/main.py
```
Enter a name, Cake or Muffin, a positive whole-number quantity, a positive finite unit price, and Y/N for delivery.

## Rules and assumptions
The service charge is 5% of the item subtotal. Delivery is RM 5.00 for Y, following the supplied example, and RM 0.00 for N. The user enters the price; the sheet does not supply a fixed cake/muffin price list. This tutorial uses floating-point arithmetic and formats outputs to two decimal places.

## Sample
Name izzad, Cake, quantity 2, unit price RM 3.00, delivery Y:
- Subtotal: RM 6.00
- Service charge: RM 0.30
- Delivery: RM 5.00
- Grand total: RM 11.30

## Demonstration
See `demo.gif` for a terminal replay of a real program run, and `sample_output.txt` for its text output.

## Naming
The supplied link is Tutorial 5 but the drawing is titled Week 8 / Tutorial 8. It requests `main.py` in the file list and mentions `app.py` in one activity; this solution uses `main.py`, matching the file list and template.
