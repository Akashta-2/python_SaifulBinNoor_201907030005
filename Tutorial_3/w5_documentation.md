# Tutorial 3 – Café Billing Program

## 1. Problem Analysis

### 1.1 Problem Statement
A small café sells **Coffee (RM 8.50)**, **Tea (RM 6.00)** and **Sandwich (RM 12.00)**.
The cashier currently calculates every bill manually, which is slow and can lead to mistakes.
The task is to build a Python program that **automatically calculates the customer's bill** and prints a receipt.

### 1.2 Inputs
- Customer name (text)
- Coffee quantity (whole number)
- Tea quantity (whole number)
- Sandwich quantity (whole number)

### 1.3 Outputs
A printed receipt showing:
- Customer name
- Quantity of each item (Coffee, Tea, Sandwich)
- Total amount to pay in RM (2 decimal places)

### 1.4 Process Flow
1. Start the program.
2. Ask for the customer's name.
3. Ask for the quantity of coffee, tea and sandwich.
4. Calculate the total:
   `total = (coffee × 8.50) + (tea × 6.00) + (sandwich × 12.00)`
5. Print the receipt with the customer name, quantities and total.
6. End.

### 1.5 Constraints
- Only three items are sold: Coffee, Tea and Sandwich.
- Prices are fixed (RM 8.50, RM 6.00, RM 12.00).
- Quantities must be whole numbers and cannot be negative.
- The total is shown in Ringgit Malaysia (RM) with 2 decimal places.
- No tax, discount or service charge is included.

## 2. Problem Decomposition
The problem is broken into smaller tasks:

| Task | Description | Location |
|------|-------------|----------|
| Store prices | Keep the price of each item as constants | `utils.py` |
| Get input | Read customer name and valid quantities | `main.py` (`get_quantity`) |
| Calculate total | Multiply each quantity by its price and add them up | `utils.py` (`calculate_total`) |
| Print receipt | Display name, quantities and total in receipt format | `utils.py` (`print_receipt`) |
| Run program | Connect all steps together | `main.py` (`main`) |

## 3. Pseudocode

```
START

SET COFFEE_PRICE   = 8.50
SET TEA_PRICE      = 6.00
SET SANDWICH_PRICE = 12.00

FUNCTION calculate_total(coffee, tea, sandwich)
    total = coffee * COFFEE_PRICE + tea * TEA_PRICE + sandwich * SANDWICH_PRICE
    RETURN total
END FUNCTION

FUNCTION print_receipt(name, coffee, tea, sandwich, total)
    DISPLAY "===== RECEIPT ====="
    DISPLAY "Customer : " + name
    DISPLAY "Coffee   : " + coffee
    DISPLAY "Tea      : " + tea
    DISPLAY "Sandwich : " + sandwich
    DISPLAY "-------------------"
    DISPLAY "Total = RM " + total (2 decimal places)
END FUNCTION

INPUT name
INPUT coffee      (repeat until it is a whole number >= 0)
INPUT tea         (repeat until it is a whole number >= 0)
INPUT sandwich    (repeat until it is a whole number >= 0)

total = calculate_total(coffee, tea, sandwich)
print_receipt(name, coffee, tea, sandwich, total)

END
```

## 4. Code

- `utils.py` – contains the logic functions `calculate_total()` and `print_receipt()`.
- `main.py` – gets the user input and runs the program.

Run the program:
```bash
cd Tutorial_3
python main.py
```

### Sample Input
```
Customer name: Bobby
Coffee quantity: 3
Tea quantity: 3
Sandwich quantity: 2
```

### Sample Output
```
===== RECEIPT =====
Customer : Bobby
Coffee   : 3
Tea      : 3
Sandwich : 2
-------------------
Total = RM 67.50
```
