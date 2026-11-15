"""Calculate three quiz marks and repeat for another student."""
import math


def read_mark(prompt):
    while True:
        try:
            mark = float(input(prompt))
            if math.isfinite(mark) and 0 <= mark <= 100:
                return mark
        except ValueError:
            pass
        print("Enter a mark from 0 to 100.")


def main():
    choice = "y"
    # Iteration: process another student while the user chooses yes.
    while choice == "y":
        # Sequence: collect three marks, then calculate the average.
        quiz_1 = read_mark("Enter Quiz 1 mark: ")
        quiz_2 = read_mark("Enter Quiz 2 mark: ")
        quiz_3 = read_mark("Enter Quiz 3 mark: ")
        average = (quiz_1 + quiz_2 + quiz_3) / 3
        print(f"Average: {average:.2f}")
        # Selection: use the unrounded average for the pass/fail decision.
        if average >= 50:
            print("Pass")
        else:
            print("Fail")
        while True:
            choice = input("Continue? Select Y/N: ").strip().lower()
            if choice in ("y", "n"):
                break
            print("Enter Y or N.")
    print("Program Ended")


if __name__ == "__main__":
    main()
