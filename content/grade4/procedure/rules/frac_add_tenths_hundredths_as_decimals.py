"""Grade 4: frac_add_tenths_hundredths_as_decimals's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Values are written the way the problems' givens are: fractions "7/10", mixed numbers "1 54/100", decimals "1.54",
whole numbers as numbers. The method's own step puts a whole number made from part of the sum together with the
fraction left over, as a mixed number; the rest are other skills used whole.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a decimal "1.54", a fraction "7/10" or a mixed number "1 54/100"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    w, _, f = v.strip().rpartition(" ")
    return int(w or 0) + _F(f)


def _den(v):
    if not isinstance(v, str) or "/" not in v:
        raise ValueError(v)
    return int(v.strip().rsplit("/", 1)[1])


def _decimal(q):
    """q as a decimal with as few places as it needs (none for a whole number, which is a number)."""
    for places in (0, 1, 2):
        n = q * 10 ** places
        if n.denominator == 1:
            n = int(n)
            if places == 0:
                return n
            s = str(n).rjust(places + 1, "0")
            return s[:-places] + "." + s[-places:]
    raise ValueError("not in hundredths")


def _sum(xs):
    if not {_den(x) for x in xs} <= {10, 100}:
        raise ValueError("not tenths and hundredths")
    return _decimal(sum((_value(x) for x in xs), _F(0)))


def _join(w, x):
    """A whole number and a fraction less than 1 as one mixed number, the fraction as written."""
    if isinstance(w, bool) or not isinstance(w, int) or not 0 <= _value(x) < 1:
        raise ValueError((w, x))
    if _value(x) == 0:
        return w
    return f"{w} {x.strip()}" if w else x.strip()


RULES = {
    "frac_add_tenths_hundredths_as_decimals": {
        "result": {
            "words": "the sum of fractions in tenths and hundredths, written as a decimal; any number equal to it "
                     "counts",
            "run": _sum,
            "same": lambda v: str(_value(v)),
        },
        "join": {
            "words": "a whole number and a fraction less than 1 written together as one mixed number: the whole "
                     "number, then the fraction",
            "run": _join,
            "same": lambda v: [str(_value(v)), _den(v) if isinstance(v, str) else 1],
        },
    },
}
