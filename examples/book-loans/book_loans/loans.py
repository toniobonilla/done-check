from datetime import date, timedelta
from decimal import Decimal

LOAN_DAYS = 14
FEE_PER_DAY = Decimal("0.50")


def due_date(loaned_on: date) -> date:
    """Return the date a book borrowed on `loaned_on` must be back."""
    return loaned_on + timedelta(days=LOAN_DAYS)


def late_fee(due: date, returned: date) -> Decimal:
    """Return the fee for a book due on `due` and brought back on `returned`."""
    days_late = max((returned - due).days, 0)
    return days_late * FEE_PER_DAY
