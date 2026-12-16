"""Grade 4: money_short_of's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount of money is written as the problems write it: dollars with a
decimal point and two places ("$3.59"), a count of dollars and cents ("7 dollars 4 cents"), or, where it is a whole
number of dollars, the number of dollars; coins and notes are a record of how many of each kind. Whether the amounts cover the price is [true], or
[false, how much more is needed].
"""
import re as _re
from fractions import Fraction as _F

# What one of each kind of coin or note is worth, in cents.
_CENTS = {"penny": 1, "nickel": 5, "dime": 10, "quarter": 25, "half dollar": 50, "dollar": 100}


def _cents(a):
    """An amount of money as an exact number of cents. A plain number is a number of dollars; [d, c] is d dollars
    and c cents; a string is written as money is: "$7.04", "$3", "59¢", "7 dollars 4 cents", "1 dollar", "13 cents",
    or a number of dollars as a fraction or mixed number ("72/100", "1 15/100")."""
    if isinstance(a, bool):
        raise ValueError(a)
    if isinstance(a, int):
        return _F(a * 100)
    if isinstance(a, list) and len(a) == 2 and all(isinstance(x, int) and not isinstance(x, bool) for x in a):
        return _F(a[0] * 100 + a[1])
    if isinstance(a, dict):
        return _F(sum(n * _CENTS[c] for c, n in a.items()))
    s = str(a).strip().replace(",", "")
    m = _re.fullmatch(r"\$(\d+)(?:\.(\d\d))?", s)
    if m:
        return _F(int(m[1]) * 100 + int(m[2] or 0))
    m = _re.fullmatch(r"(\d+)\s*¢", s)
    if m:
        return _F(int(m[1]))
    m = _re.fullmatch(r"(?:(\d+) dollars?)?\s*(?:(\d+) cents?)?", s)
    if m and (m[1] or m[2]):
        return _F(int(m[1] or 0) * 100 + int(m[2] or 0))
    m = _re.fullmatch(r"(?:(\d+)\s+)?(\d+)/(\d+)", s)
    if m and int(m[3]):
        return (int(m[1] or 0) + _F(int(m[2]), int(m[3]))) * 100
    raise ValueError(f"not an amount of money: {a!r}")


def _whole_cents(a):
    c = _cents(a)
    if c.denominator != 1:
        raise ValueError(f"not a whole number of cents: {a!r}")
    return int(c)


def _amount(c):
    """A number of cents written as the solutions write amounts: a number of dollars where it is whole, else
    "d dollars c cents" (or "c cents" under a dollar)."""
    d, c = divmod(int(c), 100)
    if not c:
        return d
    if not d:
        return f"{c} cents"
    return f"{d} dollar{'s' if d != 1 else ''} {c} cent{'s' if c != 1 else ''}"


def _dollars(c):
    """A number of cents written as dollars with a decimal point and two places: "$3.59"."""
    c = int(c)
    if c < 0:
        raise ValueError(c)
    return f"${c // 100}.{c % 100:02d}"


def _cents_same(v):
    """The form in which two ways of writing one amount of money are equal: its number of cents."""
    return str(_cents(v))


def _verdict(short):
    """[true] where nothing more is needed, else [false, the cents still needed as dollars]."""
    return [True] if short <= 0 else [False, _dollars(short)]


RULES = {
    "money_short_of": {
        "result": {
            "words": "whether the amounts together are at least the price: [true] if they are; if not, [false, the "
                     "price less their total, in dollars written with a decimal point and two places]",
            "run": lambda amounts, price: _verdict(_whole_cents(price) - sum(_whole_cents(a) for a in amounts)),
        },
        "as_amount": {
            "words": "notes and coins as the amount of money they are worth together: each kind's count times what "
                     "one is worth, added; any way of writing that amount counts",
            "run": lambda coins: _amount(_cents(coins)),
            "same": _cents_same,
        },
        "add": {
            "words": "amounts of money added: the number of dollars where the total comes out whole, else the "
                     "dollars and cents; any way of writing the same amount counts",
            "run": lambda amounts: _amount(sum(_whole_cents(a) for a in amounts)),
            "same": _cents_same,
        },
        "subtract": {
            "words": "one amount of money less another: the number of dollars where it comes out whole, else the "
                     "dollars and cents left; any way of writing the same amount counts",
            "run": lambda a, b: _amount(_whole_cents(a) - _whole_cents(b)),
            "same": _cents_same,
        },
        "verdict": {
            "words": "from the cents still needed once the amounts are taken from the price: [true] if none are; "
                     "else [false, those cents in dollars written with a decimal point and two places]",
            "run": _verdict,
        },
    },
}
