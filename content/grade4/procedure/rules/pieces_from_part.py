"""Grade 4: pieces_from_part's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written the way the givens write it, with its units
("8 lb 4 oz"); a count of pieces is a whole number.
"""
import re as _re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind and system.
_SIZE = {"mm": (1, "lm"), "cm": (10, "lm"), "m": (1000, "lm"), "km": (1000000, "lm"),
         "in": (1, "lc"), "ft": (12, "lc"), "yd": (36, "lc"), "mi": (63360, "lc"),
         "g": (1, "wm"), "kg": (1000, "wm"), "oz": (1, "wc"), "lb": (16, "wc"),
         "mL": (1, "cm"), "L": (1000, "cm"), "c": (8, "cc"), "pt": (16, "cc"), "qt": (32, "cc"), "gal": (128, "cc"),
         "s": (1, "t"), "min": (60, "t"), "h": (3600, "t")}


def _amount(v):
    """(the amount in the smallest unit of its kind, that kind) of an amount written "8 lb 4 oz"."""
    if not isinstance(v, str):
        raise ValueError(v)
    found = _re.findall(r"([\d,]+)\s*([A-Za-z]+)", v)
    if not found or _re.sub(r"[\d,]+\s*[A-Za-z]+", "", v).strip() or any(u not in _SIZE for _, u in found):
        raise ValueError(v)
    kinds = {_SIZE[u][1] for _, u in found}
    if len(kinds) != 1:
        raise ValueError("units of different kinds")
    return sum(_F(int(q.replace(",", ""))) * _SIZE[u][0] for q, u in found), kinds.pop()


def _fit(q, s):
    tq, kq = _amount(q)
    ts, ks = _amount(s)
    if kq != ks or ts == 0 or (tq / ts).denominator != 1:
        raise ValueError("the pieces don't fit a whole number of times")
    return int(tq / ts)


def _result(p, k, s):
    if isinstance(k, bool) or not isinstance(k, int) or k < 1:
        raise ValueError(k)
    tp, kp = _amount(p)
    ts, ks = _amount(s)
    if kp != ks or ts == 0 or (k * tp / ts).denominator != 1:
        raise ValueError("the pieces don't make the whole a whole number of times")
    return int(k * tp / ts)


RULES = {
    "pieces_from_part": {
        "result": {
            "words": "how many pieces of size s make the whole amount: the whole is k times the part p, and the "
                     "count is the whole divided by s, with both in one unit",
            "run": _result,
        },
        "fit": {
            "words": "how many pieces of size s make an amount: the amount divided by s, with both in one unit",
            "run": _fit,
        },
    },
}
