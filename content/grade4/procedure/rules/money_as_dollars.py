"""Grade 4: money_as_dollars's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Coins are a record of how many of each kind; a number of cents is a
number; a number of dollars is written as a fraction or mixed number ("72/100", "1 15/100"), or as dollars with a
decimal point and two places ("$0.72").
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


def _frac(q):
    return f"{q.numerator}/{q.denominator}"


def _count_times(unit, count):
    """count times a unit fraction "n/d", over the same denominator: 7 and "1/100" -> "7/100"."""
    n, d = (int(x) for x in str(unit).split("/"))
    return f"{count * n}/{d}"


def _forms(v):
    """The form in which two right answers are equal: the amounts they write (as cents), and whether they write it
    as a fraction of a dollar, with a decimal point, or both. Several equal fractions count as one."""
    vs = v if isinstance(v, list) else [v]
    amounts = sorted({str(_cents(x)) for x in vs})
    kinds = sorted({"decimal" if str(x).strip().startswith("$") else "fraction" for x in vs})
    return [amounts, kinds]


RULES = {
    "money_as_dollars": {
        "result": {
            "words": "what the coins are worth together, as a fraction of a dollar (their cents over 100) and as "
                     "dollars written with a decimal point and two places; the fraction may be written as any equal "
                     "fraction or mixed number, and more than one of them",
            "run": lambda coins: [f"{_whole_cents(coins)}/100", _dollars(_whole_cents(coins))],
            "same": _forms,
        },
        "coin_fraction": {
            "words": "the fraction of a dollar one coin of a kind is: one over how many of them make a dollar",
            "run": lambda coin: _frac(_F(_CENTS[coin], 100)),
        },
        "count_times": {
            "words": "the fraction of a dollar some coins of one kind are: their count times the fraction of a "
                     "dollar one of them is, over the same denominator",
            "run": _count_times,
        },
        "cents": {
            "words": "the cents the coins are worth together: each kind's count times the cents one is worth, added",
            "run": lambda coins: _whole_cents(coins),
        },
        "cents_fraction": {
            "words": "a number of cents as a fraction of a dollar: the cents over 100, not simplified",
            "run": lambda cents: f"{cents}/100",
        },
        "as_decimal": {
            "words": "a number of dollars written as a fraction or mixed number, written instead as dollars with a "
                     "decimal point and two places",
            "run": lambda x: _dollars(_whole_cents(x)),
        },
    },
}
