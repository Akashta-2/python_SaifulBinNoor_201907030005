from utils import calculate_total, print_receipt


def get_quantity(prompt):
    # keep asking until the user enters a whole number that is 0 or more
    while True:
        try:
            quantity = int(input(prompt))
            if quantity >= 0:
                return quantity
            print("Quantity cannot be negative. Please try again.")
        except ValueError:
            print("Please enter a whole number.")


def main():
    name = input("Customer name: ")
    coffee = get_quantity("Coffee quantity: ")
    tea = get_quantity("Tea quantity: ")
    sandwich = get_quantity("Sandwich quantity: ")

    total = calculate_total(coffee, tea, sandwich)
    print_receipt(name, coffee, tea, sandwich, total)


if __name__ == "__main__":
    main()
