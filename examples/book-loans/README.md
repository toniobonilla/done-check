# Book loans

Due dates and late fees for a small, fictional library. It uses only the Python
standard library (tested with Python 3.13).

## Calculate a late fee

Pass the due date and the return date as `YYYY-MM-DD`:

```console
$ python -m book_loans 2030-03-15 2030-03-18
1.50
```

Fees are 0.50 per day late, up to 10.00 per loan.

## Run the tests

From this folder:

```console
python -B -m unittest discover -s tests -v
```

The task this project was built for is in [TASK.md](TASK.md).
