"""Grade 4: dec_units_in's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Values are written the way the problems' givens are: a decimal "3.6", a unit "tenths" or "hundredths", and an
amount as counts of place-value units {place value: count} with places such as "1", "0.1", "0.01".
"""
from fractions import Fraction as _F

_UNIT = {"ones": _F(1), "tenths": _F(1, 10), "hundredths": _F(1, 100)}


def _places(x):
    """Each nonzero digit of a decimal by its place value: "3.06" -> {"1": 3, "0.01": 6}."""
    whole, _, frac = x.strip().partition(".")
    out = {}
    for i, d in enumerate(reversed(whole)):
        if d != "0":
            out[str(10 ** i)] = int(d)
    for i, d in enumerate(frac, 1):
        if d != "0":
            out["0." + "0" * (i - 1) + "1"] = int(d)
    return out


def _how_many(amount, u):
    n = amount / _UNIT[u]
    if n.denominator != 1:
        raise ValueError("not a whole number of that unit")
    return int(n)


RULES = {
    "dec_units_in": {
        "result": {
            "words": "how many of the unit (tenths or hundredths) make the decimal",
            "run": lambda x, u: _how_many(_F(x), u),
        },
        "places": {
            "words": "the decimal as counts of place-value units: each digit as that many of its place's unit "
                     "(ones, tenths, hundredths and so on)",
            "run": lambda x: _places(x),
            "same": lambda v: {k: c for k, c in v.items() if c},
        },
        "rename": {
            "words": "a count of one place's unit as the same amount counted in the smaller unit u: the count times "
                     "how many of u make one of that place's unit",
            "run": lambda counts, u: _how_many(sum((_F(k) * c for k, c in counts.items()), _F(0)), u),
        },
        "total": {
            "words": "the counts of the same unit added together",
            "run": lambda parts: sum(parts),
        },
    },
}
