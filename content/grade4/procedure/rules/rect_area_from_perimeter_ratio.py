"""Grade 4: rect_area_from_perimeter_ratio's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The rectangle's width is taken as 1 part and its length as k parts.
Lengths and areas are plain numbers, in the unit of the perimeter and its square; counts of parts are plain numbers.
A step that sets up a calculation gives the values it works on: 2 × (l + w) is [2, [l, w]], and a share of an amount
into a number of equal parts is [the amount, the number of parts].
"""
import json as _json
from fractions import Fraction as _F


def _key(v):
    return _json.dumps(v, sort_keys=True)


def _int(q):
    q = _F(q)
    if q.denominator != 1:
        raise ValueError(q)
    return int(q)


def _area(P, k):
    w = _F(P, 2 * (k + 1))
    return _int(k * w * w)


def _same_formula(v):
    two = [x for x in v if not isinstance(x, list)]
    pair = [x for x in v if isinstance(x, list)]
    if len(v) != 2 or two != [2] or len(pair) != 1 or len(pair[0]) != 2:
        raise ValueError(v)
    return [2, sorted(pair[0])]


RULES = {
    "rect_area_from_perimeter_ratio": {
        "result": {
            "words": "the area of a rectangle whose length is k times its width and whose perimeter is P: the "
                     "perimeter is 2 × (k + 1) widths, so the width is P shared into 2 × (k + 1) equal parts, the "
                     "length k widths, and the area the length times the width",
            "run": _area,
        },
        "parts": {
            "words": "the width and the length in equal parts: [1 part for the width, k parts for the length]",
            "run": lambda k: [1, k],
            "same": lambda v: sorted(v),
        },
        "formula": {
            "words": "the perimeter in parts as twice the sum of the length and the width, set up: [2, [the length's "
                     "parts, the width's parts]]",
            "run": lambda parts: [2, list(parts)],
            "same": _same_formula,
        },
        "half": {
            "words": "the parts in one length and one width, half the way around: the two counts of parts added",
            "run": lambda parts: _int(sum(parts)),
        },
        "double": {
            "words": "the parts all the way around: the parts half the way around, doubled",
            "run": lambda half: 2 * half,
        },
        "share": {
            "words": "one part's length found from the perimeter, set up: [the perimeter, the number of parts it is "
                     "made of], the amount and the number of equal parts it is shared into",
            "run": lambda parts, P: [P, parts],
        },
        "factors": {
            "words": "the area as a product, set up: the length and the width, the two numbers to multiply, in "
                     "either order",
            "run": lambda l, w: [l, w],
            "same": lambda v: sorted(v, key=_key),
        },
    },
}
