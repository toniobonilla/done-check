# LIB-12: Loan due dates and late fees

The library desk calculates due dates and late fees by hand. We want a small
module and a command that do it.

## Acceptance criteria

1. `due_date` returns the date 14 days after the loan date.
2. `late_fee` charges 0.50 per day late, and a single loan never costs more
   than 10.00.
3. Returning a book on or before its due date costs nothing.
4. `python -m book_loans DUE RETURNED` prints the fee with two decimals. If a
   date is not valid, it prints an error message and exits with code 2.
5. The README documents how to calculate a late fee from the command line,
   with one example of a late return and one of an invalid date.
6. The desk staff have tried the command on the front desk computer and
   approved it.
