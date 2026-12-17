"""Grade 4: square_side_from_perimeter's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A length with its unit is written as given ("5 yd 1 ft 4 in",
"0.48 m"); a length in the unit the problem asks for is a plain number. A step that sets up the division for a later
step gives [the perimeter, 4], the values that division works on.
"""
import re as _re
from fractions import Fraction as _F

# each unit's size in a common unit of its kind (inches; millimetres)
_SIZE = {"in": (_F(1), "us"), "ft": (_F(12), "us"), "yd": (_F(36), "us"), "mi": (_F(63360), "us"),
         "mm": (_F(1), "si"), "cm": (_F(10), "si"), "m": (_F(1000), "si"), "km": (_F(1000000), "si")}


def _num(q):
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _length(p):
    """(size in the common unit, kind) of a length written with its units."""
    parts = _re.findall(r"([\d.,/]+)\s*([a-z]+)", p)
    if not parts or _re.sub(r"[\d.,/]+\s*[a-z]+", "", p).strip():
        raise ValueError(p)
    kinds = {_SIZE[u][1] for _, u in parts}
    if len(kinds) != 1:
        raise ValueError(p)
    return sum(_F(n.replace(",", "")) * _SIZE[u][0] for n, u in parts), kinds.pop()


def _side(p=None, to=None, P=None):
    if P is not None:
        return _num(_F(P) / 4)
    size, kind = _length(p)
    if _SIZE[to][1] != kind:
        raise ValueError(to)
    return _num(size / _SIZE[to][0] / 4)


def _decimal_parts(x):
    """A decimal written as its tenths and its hundredths, each a fraction ("0.48" -> ["4/10", "8/100"])."""
    whole, _, frac = str(x).partition(".")
    if not _re.fullmatch(r"\d*", whole) or not _re.fullmatch(r"\d{1,2}", frac):
        raise ValueError(x)
    frac = frac.ljust(2, "0")
    out = [whole] if whole.strip("0") else []
    return out + [f"{frac[0]}/10", f"{frac[1]}/100"]


RULES = {
    "square_side_from_perimeter": {
        "result": {
            "words": "the length of one side of the square: its perimeter, in the unit asked for, divided by 4",
            "run": _side,
        },
        "setup": {
            "words": "a square's four sides are equal, so its perimeter is 4 times a side: the perimeter and 4, the "
                     "values the division that gives a side works on",
            "run": lambda p=None, P=None: [P if p is None else p, 4],
        },
        "split": {
            "words": "a decimal written as its parts: its tenths as a fraction over 10 and its hundredths as a "
                     "fraction over 100 (and its whole number, if any)",
            "run": _decimal_parts,
            "same": lambda v: [x for x in v if not str(x).startswith("0/")],
        },
    },
}
