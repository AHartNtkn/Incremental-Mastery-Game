"""Grade 4: notched_rect_design_area's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The figure is a rectangle with a rectangular notch cut into the middle
of one long side. Its side lengths are a record {"bottom", "height", "notch_width", "notch_depth", "top": [the two
pieces of the notched side]}, each a length with its unit ("30 ft", "2 1/2 m"), all in one unit. A rectangle is
[one side, the other side] and a calculation still to be done is the list of the rectangles it works on, the sides
as numbers in that unit (a whole number, or a mixed number "3 1/2"). An area is a number of square units of that
unit.
"""
import re
from fractions import Fraction as _F


def _num(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip().replace(",", "")
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    return _F(s)


def _length(v):
    """A length "2 1/2 m" as (exact number, unit)."""
    m = re.fullmatch(r"\s*(\d[\d,]*(?:\.\d+)?(?:\s+\d+/\d+)?|\d+/\d+)\s*([A-Za-z]+)\s*", str(v))
    if not m:
        raise ValueError(v)
    return _num(m[1]), m[2]


def _sides(lengths):
    """The figure's lengths as exact numbers, all in one unit, or ValueError."""
    keys = ("bottom", "height", "notch_width", "notch_depth")
    ls = [_length(lengths[k]) for k in keys] + [_length(t) for t in lengths["top"]]
    if len({u for _, u in ls}) != 1 or len(lengths["top"]) != 2:
        raise ValueError(lengths)
    return [q for q, _ in ls]


def _fit(lengths):
    """Whether the lengths fit together: the notched side's two pieces and the notch's width make the bottom, the
    notch, in the middle, has equal pieces on either side, and it is less deep than the figure is high."""
    try:
        b, h, w, d, t1, t2 = _sides(lengths)
    except (ValueError, KeyError, TypeError):
        return False
    return all(q > 0 for q in (b, h, w, d, t1, t2)) and t1 + w + t2 == b and t1 == t2 and d < h and b > h


def _area(lengths):
    b, h, w, d, _, _ = _sides(lengths)
    return b * h - w * d


def _rect_area(r):
    a, b = r
    return _num(a) * _num(b)


def _cut(result, lengths):
    """Rectangles the figure is cut into: two or more, none longer than the figure, their areas adding to its area."""
    if not _fit(lengths) or not isinstance(result, list) or len(result) < 2:
        return False
    b, h = _sides(lengths)[:2]
    try:
        return (all(len(r) == 2 and max(map(_num, r)) <= b and min(map(_num, r)) <= h for r in result)
                and sum(map(_rect_area, result)) == _area(lengths))
    except (ValueError, TypeError):
        return False


def _whole_less_notch(lengths):
    b, h, w, d, _, _ = _sides(lengths)
    return [[_write(b), _write(h)], [_write(d), _write(w)]]


def _write(q):
    if q.denominator == 1:
        return q.numerator
    w, r = divmod(q, 1)
    return f"{int(w)} {r.numerator}/{r.denominator}" if w else f"{r.numerator}/{r.denominator}"


def _distribute(a, b):
    """a times a mixed number b, set up as a times b's whole part and a times its fraction part."""
    q = _num(b)
    w = q.numerator // q.denominator
    if not w or w == q:
        raise ValueError(b)
    return [[a, w], [a, _write(q - w)]]


def _same_rects(v):
    """Rectangles, each side order not mattering, the list's order not mattering."""
    return sorted(sorted(str(_num(s)) for s in r) for r in v)


def _same_ordered(v):
    """Rectangles in order (the first less the second), each one's side order not mattering."""
    return [sorted(str(_num(s)) for s in r) for r in v]


def _result(result, figure):
    if not (isinstance(result, list) and len(result) == 2 and isinstance(result[0], dict)):
        return False
    lengths, area = result
    if not _fit(lengths):
        return False
    try:
        a = _num(area) if not isinstance(area, str) or not re.search(r"[A-Za-z]", area) \
            else _num(re.match(r"\s*([\d,./ ]+?)\s*[A-Za-z]", area)[1])
    except (ValueError, TypeError):
        return False
    return a == _area(lengths)


RULES = {
    "notched_rect_design_area": {
        "result": {
            "words": "side lengths for the figure that fit together, and its area: the whole rectangle's area less "
                     "the notch's, or the areas of rectangles it is cut into, added",
            "check": _result,
        },
        "lengths": {
            "words": "side lengths for the figure that fit together: the notched side's two equal pieces and the "
                     "notch's width add to the opposite side, and the notch is less deep than the figure is high",
            "check": lambda result, figure: _fit(result),
        },
        "cut": {
            "words": "rectangles the figure is cut into along lines through its corners, each one's two sides read "
                     "from the figure's lengths (a difference of two of them where a side runs beside the notch); "
                     "their areas add to the figure's",
            "check": _cut,
        },
        "expression": {
            "words": "the area as a calculation: the product of each rectangle's two sides, added",
            "run": lambda rectangles: rectangles,
            "same": _same_rects,
        },
        "whole_less_notch": {
            "words": "the area as a calculation: the whole rectangle's sides' product (bottom times height) less "
                     "the notch's (its depth times its width)",
            "run": _whole_less_notch,
            "same": _same_ordered,
        },
        "distribute": {
            "words": "a whole number times a mixed number, set up as the whole number times the mixed number's "
                     "whole part plus the whole number times its fraction part",
            "run": _distribute,
            "same": _same_rects,
        },
    },
}
