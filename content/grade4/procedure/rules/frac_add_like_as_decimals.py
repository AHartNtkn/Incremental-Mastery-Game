"""Grade 4: frac_add_like_as_decimals's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Every step of this method uses another skill whole (a fraction written as a decimal, decimals added), so it has no
own steps: only its result. Values are written the way the problems' givens are: fractions "7/10", decimals "0.8",
whole numbers as numbers.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a decimal "0.8", a fraction "7/10" or a mixed number "1 3/10"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    w, _, f = v.strip().rpartition(" ")
    return int(w or 0) + _F(f)


def _decimal(q):
    """q as a decimal with as few places as it needs (none for a whole number, which is a number)."""
    for places in range(0, 7):
        n = q * 10 ** places
        if n.denominator == 1:
            n = int(n)
            if places == 0:
                return n
            s = str(n).rjust(places + 1, "0")
            return s[:-places] + "." + s[-places:]
    raise ValueError("not a decimal")


def _den(v):
    """The denominator a fraction or mixed number is written with."""
    if not isinstance(v, str) or "/" not in v:
        raise ValueError(v)
    return int(v.strip().rsplit("/", 1)[1])


def _takes(xs):
    try:
        return len(xs) >= 2 and len({_den(x) for x in xs}) == 1 and _den(xs[0]) in (10, 100)
    except ValueError:
        return False


def _sum(xs):
    if len({_den(x) for x in xs}) != 1:
        raise ValueError("the denominators differ")
    return _decimal(sum((_value(x) for x in xs), _F(0)))


RULES = {
    "frac_add_like_as_decimals": {
        "result": {
            "words": "the sum of fractions that share a denominator of 10 or 100, written as a decimal; any number "
                     "equal to it counts",
            "run": _sum,
            "takes": _takes,
            "same": lambda v: str(_value(v)),
        },
    },
}
