"""Grade 4: decimal_to_fraction's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Values are written the way the problems' givens are: a decimal "0.47", a fraction "47/100", a mixed number
"3 6/10", and an amount as counts of place-value units {place value: count} with places "1", "0.1", "0.01".
"""
from fractions import Fraction as _F

_DEN = {"0.1": 10, "0.01": 100}


def _count_fraction(n):
    """A count of tenths or hundredths, {"0.01": 47}, as a fraction."""
    if not isinstance(n, dict) or len(n) != 1:
        raise ValueError(n)
    (u, c), = n.items()
    return _written(c, _DEN[u])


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


def _written(n, den):
    """n/den, with a whole part, if any, written as a mixed number."""
    w, r = divmod(n, den)
    if w == 0:
        return f"{r}/{den}"
    return f"{w} {r}/{den}" if r else f"{n}/{den}"


def _to_fraction(x):
    whole, _, frac = x.strip().partition(".")
    if len(frac) not in (1, 2):
        raise ValueError("not a decimal to tenths or hundredths")
    den = 10 ** len(frac)
    return _written(int(whole or "0") * den + int(frac), den)


def _value_and_den(f):
    """A fraction or mixed number as (its exact value, its denominator): equal forms with the same denominator."""
    s = f.strip()
    w, _, fr = s.rpartition(" ")
    n, d = fr.split("/")
    return [str(int(w or "0") + _F(int(n), int(d))), int(d)]


def _same(v):
    return [_value_and_den(f) for f in v] if isinstance(v, list) else _value_and_den(v)


RULES = {
    "decimal_to_fraction": {
        "result": {
            "words": "the decimal as a fraction with denominator 10 if it has one place after the point and 100 if it "
                     "has two, the digits after the point as the numerator, not simplified; a whole part, if any, "
                     "written as a mixed number (for a list of decimals, each one)",
            "run": lambda x: [_to_fraction(y) for y in x] if isinstance(x, list) else _to_fraction(x),
            "same": _same,
        },
        "places": {
            "words": "the decimal as counts of place-value units: each digit as that many of its place's unit "
                     "(ones, tenths, hundredths and so on)",
            "run": lambda x: _places(x),
            "same": lambda v: {k: c for k, c in v.items() if c},
        },
        "fraction": {
            "words": "a count of tenths or hundredths as a fraction: the count over 10 for tenths or over 100 for "
                     "hundredths, a whole part, if any, written as a mixed number",
            "run": _count_fraction,
            "same": _same,
        },
    },
}
