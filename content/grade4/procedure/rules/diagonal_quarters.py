"""Grade 4: diagonal_quarters's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Values are written the way the problems' givens are: a point is [x, y], a segment [[x, y], [x, y]], a triangle the
list of its three corners, and the rectangle {"polygon": its corners in order, "segments": its two diagonals}.
"""
from fractions import Fraction as _F


def _q(p):
    return (_F(str(p[0])), _F(str(p[1])))


def _out(q):
    return [int(c) if c.denominator == 1 else float(c) for c in q]


def _d2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def _area(ps):
    ps = [_q(p) for p in ps]
    return abs(sum(ps[i][0] * ps[i - 1][1] - ps[i - 1][0] * ps[i][1] for i in range(len(ps)))) / 2


def _crossing(s, t):
    """Where the lines through segments s and t cross."""
    (x1, y1), (x2, y2) = (_q(p) for p in s)
    (x3, y3), (x4, y4) = (_q(p) for p in t)
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / den, (a * (y3 - y4) - (y1 - y2) * b) / den)


def _pieces(rect):
    ps = rect["polygon"]
    c = _out(_crossing(*rect["segments"]))
    return [[ps[i], ps[(i + 1) % len(ps)], c] for i in range(len(ps))]


def _sides(tri):
    a, b, c = (_q(p) for p in tri)
    return sorted([_d2(a, b), _d2(b, c), _d2(c, a)])


def _halve(tri):
    """Cut an isosceles triangle from the corner where its equal sides meet to the middle of the opposite side."""
    qs = [_q(p) for p in tri]
    for i in range(3):
        apex, b1, b2 = qs[i], qs[(i + 1) % 3], qs[(i + 2) % 3]
        if _d2(apex, b1) == _d2(apex, b2):
            foot = ((b1[0] + b2[0]) / 2, (b1[1] + b2[1]) / 2)
            return [[_out(b1), _out(foot), _out(apex)], [_out(foot), _out(b2), _out(apex)]]
    raise ValueError("not isosceles")


def _legs(tri):
    """The squared legs of a right triangle."""
    s = _sides(tri)
    if s[0] + s[1] != s[2]:
        raise ValueError("not a right triangle")
    return s[0], s[1]


def _cover(halves, triangle):
    """Whether the two halves, put side by side along a leg, make a triangle that exactly covers the triangle."""
    l1, l2 = _legs(halves[0])
    if _legs(halves[1]) != (l1, l2):
        return False
    s = _sides(triangle)
    equal, base = (s[0], s[2]) if s[0] == s[1] else (s[1], s[0]) if s[1] == s[2] else (None, None)
    return equal == l1 + l2 and base in (4 * l1, 4 * l2)


def _conclude(pieces, covers):
    """Fourths: a piece of each kind covers the other, and the pieces come in two pairs of matching pieces."""
    shapes = [tuple(_sides(p)) for p in pieces]
    return bool(covers) and len(pieces) == 4 and all(shapes.count(s) >= 2 for s in shapes)


def _same_pieces(v):
    return sorted(sorted(_out(_q(p)) for p in t) for t in v)


RULES = {
    "diagonal_quarters": {
        "result": {
            "words": "whether the 4 pieces the two diagonals cut the rectangle into all have the same area",
            "run": lambda rect: len({_area(t) for t in _pieces(rect)}) == 1,
        },
        "pieces": {
            "words": "the 4 triangles the two diagonals cut the rectangle into: each side of the rectangle with the "
                     "point where the diagonals cross",
            "run": lambda rect: _pieces(rect),
            "same": _same_pieces,
        },
        "halve": {
            "words": "the two halves of a triangle with two equal sides, cut from the corner where the equal sides "
                     "meet to the middle of the opposite side",
            "run": lambda triangle: _halve(triangle),
            "same": _same_pieces,
        },
        "cover": {
            "words": "whether the two halves, put side by side along matching legs, make a triangle that exactly "
                     "covers the other triangle (so the two have equal area)",
            "run": lambda halves, triangle: _cover(halves, triangle),
        },
        "conclude": {
            "words": "whether the 4 pieces are fourths: they are when a piece of one kind covers a piece of the other "
                     "kind and the pieces come in two pairs of matching pieces",
            "run": lambda pieces, covers: _conclude(pieces, covers),
        },
    },
}
