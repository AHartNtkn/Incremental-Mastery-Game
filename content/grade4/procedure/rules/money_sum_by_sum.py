"""Grade 4: money_sum_by_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A sum of money is a record of how many of each coin or bill it has
({"penny": 89, "dime": 5}); an amount of dollars is a fraction "139/100", a mixed number "1 39/100" or a decimal
"1.39", as written.
"""
import re
from fractions import Fraction as _F

_CENTS = {"penny": 1, "nickel": 5, "dime": 10, "quarter": 25, "half dollar": 50, "half-dollar": 50, "dollar": 100}


def _cents(coins):
    out = 0
    for name, n in coins.items():
        k = name.strip().lower()
        k = {"pennies": "penny", "dollars": "dollar"}.get(k, k[:-1] if k.endswith("s") and k[:-1] in _CENTS else k)
        out += _CENTS[k] * n
    return out


def _value(v):
    """An amount of dollars, written as a whole number, decimal, fraction or mixed number, as an exact number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip().replace(",", "")
    if s.startswith("$"):
        s = s[1:]
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        return int(m.group(1)) + _F(int(m.group(2)), int(m.group(3)))
    if re.fullmatch(r"\d+/\d+|\d+(\.\d+)?|\.\d+", s):
        return _F(s)
    raise ValueError(v)



RULES = {
    "money_sum_by_sum": {
        "result": {
            "words": "the two sums' total in dollars: each sum's coins and bills as cents over 100, the two added, "
                     "written with a decimal point and two places or as a mixed number of dollars over 100",
            "run": lambda a, b: f"${(_cents(a) + _cents(b)) // 100}.{(_cents(a) + _cents(b)) % 100:02d}",
            "same": lambda v: str(_value(v)),
        },
        "dollars": {
            "words": "a sum of coins as a fraction of a dollar: each coin's value in cents times how many there are, "
                     "added, over 100",
            "run": lambda coins: f"{_cents(coins)}/100",
        },
    },
}
