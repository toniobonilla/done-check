import argparse
from datetime import date

from .loans import late_fee


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="book_loans", description="Calculate the late fee for a loan."
    )
    parser.add_argument("due", type=date.fromisoformat, help="YYYY-MM-DD")
    parser.add_argument("returned", type=date.fromisoformat, help="YYYY-MM-DD")
    args = parser.parse_args()
    print(f"{late_fee(args.due, args.returned):.2f}")


if __name__ == "__main__":
    main()
