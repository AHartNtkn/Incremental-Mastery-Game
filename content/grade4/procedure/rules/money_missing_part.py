"""Grade 4: money_missing_part's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount of money is written as the problems write it: dollars with a
decimal point and two places ("$3.59"), a count of dollars and cents ("7 dollars 13 cents"), or, where it is a
whole number of dollars, the number of dollars; coins and notes are a record of how many of each kind.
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


def _rename(a):
    """The amount with one of its dollars written as 100 cents: "4 dollars" -> "3 dollars 100 cents"."""
    d, c = divmod(_whole_cents(a), 100)
    if d < 1:
        raise ValueError("no dollar to rename")
    d -= 1
    dollars = f"{d} dollar{'s' if d != 1 else ''} " if d else ""
    return f"{dollars}{c + 100} cents"


RULES = {
    "money_missing_part": {
        "result": {
            "words": "the whole amount less the part (the part's dollars and coins worth what they are together), "
                     "in dollars written with a decimal point and two places",
            "run": lambda whole, part: _dollars(_whole_cents(whole) - _whole_cents(part)),
        },
        "subtract": {
            "words": "one amount of money less another: the number of dollars where it comes out whole, else the "
                     "dollars and cents left; any way of writing the same amount counts",
            "run": lambda a, b: _amount(_whole_cents(a) - _whole_cents(b)),
            "same": _cents_same,
        },
        "rename": {
            "words": "the amount with one of its dollars renamed as 100 cents, added to the cents it already has",
            "run": _rename,
        },
        "write": {
            "words": "a number of dollars and a number of cents written together as dollars with a decimal point "
                     "and two places: the dollars before the point, the cents as the two places after it",
            "run": lambda dollars, cents: _dollars(dollars * 100 + cents),
        },
    },
}
