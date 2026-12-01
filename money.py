"""Expenses as data: the Expense record, a builder for tests and money totals."""
from dataclasses import dataclass, asdict


@dataclass
class Expense:
    """One spent amount with its currency, category and note."""
    amount: float
    currency: str = 'EUR'
    category: str = 'other'
    note: str = ''


DEFAULTS = asdict(Expense(0))


def make_expense(**fields):
    """Build an Expense; fields we do not pass come from DEFAULTS."""
    return Expense(**{**DEFAULTS, **fields})


def total(expenses, category=None):
    """Sum the amounts, all of them or only one category."""
    if category is None:
        return sum([e.amount for e in expenses])
    return sum([e.amount for e in expenses if e.category == category])


def by_category(expenses):
    """Return {category: total} with the categories in alphabetical order."""
    categories = sorted({e.category for e in expenses})
    return {c: total(expenses, c) for c in categories}


def sample_expenses(count=3, **overrides):
    """Return count test expenses (10, 20, ...); overrides apply to each one."""
    return [make_expense(**{'amount': 10 * n, 'note': f'Item {n}', **overrides})
            for n in range(1, count + 1)]
