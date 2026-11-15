"""Evaluate the movie theatre admission rule."""

def can_enter(age, accompanied_by_adult, valid_ticket):
    return (age >= 13 or accompanied_by_adult) and valid_ticket


def read_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Enter Y or N.")


def main():
    while True:
        try:
            age = int(input("Age: "))
            if age >= 0:
                break
        except ValueError:
            pass
        print("Enter a non-negative whole number.")
    adult = read_yes_no("Accompanied by an adult? (Y/N): ")
    ticket = read_yes_no("Valid ticket? (Y/N): ")
    print("Admission allowed" if can_enter(age, adult, ticket) else "Admission denied")


if __name__ == "__main__":
    main()
