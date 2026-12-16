"""Grade 4: lines_relation's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A figure is a record, as the problems' givens write it: "points", from
each label to [x, y], and "segments"; a line or side is named by its two points' labels ("EF"); a line drawn is [[x,
y], [x, y]], two points it passes through. The result is "parallel", "perpendicular" or "neither".
"""
import math as _math


_TOL = 0.01  # how far a drawing may be off: the sine (for parallel) or cosine (for perpendicular) of the angle


def _dir(seg):
    (x1, y1), (x2, y2) = seg
    return x2 - x1, y2 - y1


def _relation(s, t):
    (ax, ay), (bx, by) = _dir(s), _dir(t)
    na, nb = _math.hypot(ax, ay), _math.hypot(bx, by)
    if na == 0 or nb == 0:
        raise ValueError("a line through one point only")
    if abs(ax * by - ay * bx) <= _TOL * na * nb:
        return "parallel"
    if abs(ax * bx + ay * by) <= _TOL * na * nb:
        return "perpendicular"
    return "neither"


def _seg(figure, name):
    pts = figure["points"]
    if len(name) != 2 or name[0] not in pts or name[1] not in pts:
        raise ValueError(f"no line {name!r} in the figure")
    return [pts[name[0]], pts[name[1]]]


def _crosses(line, seg):
    """Whether the whole line through two points meets the segment."""
    (x1, y1), (x2, y2) = line

    def side(p):
        return (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)
    a, b = side(seg[0]), side(seg[1])
    return a * b <= 0


def _is_crossing_perpendicular(result, figure, lines):
    first, second = (_seg(figure, n) for n in lines)
    return (_relation(result, first) == "perpendicular" and _crosses(result, first)
            and _crosses(result, second))


def _test(line, segment):
    r = _relation(segment, line)
    return {"perpendicular": "parallel", "parallel": "perpendicular", "neither": "neither"}[r]


RULES = {
    "lines_relation": {
        "result": {
            "words": "how the two lines run: parallel if they run the same way and never meet however far they are "
                     "made longer, perpendicular if they meet making right angles, neither otherwise",
            "run": lambda figure, lines: _relation(*(_seg(figure, n) for n in lines)),
        },
        "perpendicular": {
            "words": "a line drawn perpendicular to the first of the two lines, crossing both",
            "check": _is_crossing_perpendicular,
        },
        "test": {
            "words": "a line perpendicular to the first line, and the second: parallel if the second is also "
                     "perpendicular to it, perpendicular if the second runs the same way as it, neither otherwise",
            "run": _test,
        },
    },
}
