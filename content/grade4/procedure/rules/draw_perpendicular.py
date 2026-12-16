"""Grade 4: draw_perpendicular's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a point is
[x, y], a line or a segment through two points [[x, y], [x, y]]. The right angle template's place is written as its
edge lying on the line, from its corner: [corner, a point along that edge]. Where the template's corner goes is
free, so each rule checks.
"""


def _pt(p):
    if not (isinstance(p, list) and len(p) == 2 and all(isinstance(c, (int, float)) and not isinstance(c, bool)
                                                         for c in p)):
        raise ValueError(f"not a point: {p!r}")
    return p


def _seg(s):
    """A line or segment through two different points [[x, y], [x, y]]; a given record of lines gives its line."""
    if isinstance(s, dict):
        if len(s.get("lines") or []) != 1:
            raise ValueError("not a record of one line")
        s = s["lines"][0]
    if not (isinstance(s, list) and len(s) == 2):
        raise ValueError(f"not a line: {s!r}")
    a, b = _pt(s[0]), _pt(s[1])
    if a == b:
        raise ValueError("a line needs two different points")
    return a, b


def _dir(s):
    a, b = _seg(s)
    return b[0] - a[0], b[1] - a[1]


def _on(p, s):
    """Whether the point lies on the line through the segment."""
    (a, _), (dx, dy) = _seg(s), _dir(s)
    return dx * (p[1] - a[1]) - dy * (p[0] - a[0]) == 0


def _parallel(s, t):
    (dx, dy), (ex, ey) = _dir(s), _dir(t)
    return dx * ey - dy * ex == 0


def _perpendicular(s, t):
    (dx, dy), (ex, ey) = _dir(s), _dir(t)
    return dx * ex + dy * ey == 0


def _place(result, line):
    a, b = _seg(result)
    return _on(a, line) and _on(b, line)


def _draw(result, side):
    return _on(_seg(side)[0], result) and _perpendicular(result, side)


RULES = {
    "draw_perpendicular": {
        "result": {
            "words": "the line through the point at a right angle to the given line (where no point of the line is "
                     "named, any line at a right angle to it, which crosses it at some point)",
            "check": lambda result, line, point=None: _perpendicular(result, line) and (
                point is None or (_on(_pt(point), line) and _on(point, result))),
        },
        "place": {
            "words": "the template laid with one edge along the line and its corner at the point: that edge, from "
                     "the corner, lies on the line",
            "check": _place,
        },
        "draw": {
            "words": "the line drawn along the template's other edge: the line through the template's corner at a "
                     "right angle to the edge lying on the given line",
            "check": _draw,
        },
    },
}
