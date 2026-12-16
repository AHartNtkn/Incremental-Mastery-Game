"""Grade 4: complete_symmetric's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a point is
[x, y], a segment or a line through two points is [[x, y], [x, y]].
"""
from fractions import Fraction as _F


def _num(q):
    """An exact number as a whole number where it is one."""
    return int(q) if q.denominator == 1 else q


def _is_point(v):
    return isinstance(v, list) and len(v) == 2 and all(isinstance(c, (int, float)) for c in v)


def _reflect_point(p, line):
    (x1, y1), (x2, y2) = line
    dx, dy = _F(x2 - x1), _F(y2 - y1)
    t = ((p[0] - x1) * dx + (p[1] - y1) * dy) / (dx * dx + dy * dy)
    fx, fy = x1 + t * dx, y1 + t * dy
    return [_num(2 * fx - p[0]), _num(2 * fy - p[1])]


def _on_line(p, line):
    (x1, y1), (x2, y2) = line
    return (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) == 0


def _reflect(piece, line):
    return _reflect_point(piece, line) if _is_point(piece) else [_reflect_point(p, line) for p in piece]


def _same_piece(v):
    return v if _is_point(v) else sorted(v)


def _sides(half):
    sides = []
    if half.get("path"):
        ps = half["path"]
        sides += [[ps[i], ps[i + 1]] for i in range(len(ps) - 1)]
    if half.get("polygon"):
        ps = half["polygon"]
        sides += [[ps[i], ps[(i + 1) % len(ps)]] for i in range(len(ps))]
    return sides


RULES = {
    "complete_symmetric": {
        "result": {
            "words": "the mirror image across the line of every side of the half that doesn't lie on the line, as a "
                     "set of segments (a segment's two ends in either order)",
            "run": lambda half: [_reflect(s, half["line"]) for s in _sides(half)
                                 if not all(_on_line(p, half["line"]) for p in s)],
            "same": lambda v: sorted(sorted(s) for s in (v if not _is_point(v[0]) else [v])),
        },
        "reflect": {
            "words": "a point's or a segment's mirror image across the line: each point goes to the point as far from "
                     "the line on the other side, along the perpendicular to the line",
            "run": lambda piece, line: _reflect(piece, line),
            "same": _same_piece,
        },
    },
}
