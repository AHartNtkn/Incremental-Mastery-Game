"""Grade 4: draw_parallel's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a point is
[x, y], a line or a segment through two points [[x, y], [x, y]]. The right angle template's place is written as its
side lying on a line, from its corner: [corner, a point along that side]. Several results are right at each step
(where the template goes, how far it slides), so each rule checks.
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


def _straightedge(result, side):
    return _on(_seg(side)[0], result) and _perpendicular(result, side)


def _slide(result, straightedge):
    corner = _seg(result)[0]
    return _on(corner, straightedge) and corner != _seg(straightedge)[0] and _perpendicular(result, straightedge)


def _draw(result, side):
    a, b = _seg(side)
    return _on(a, result) and _on(b, result)


RULES = {
    "draw_parallel": {
        "result": {
            "words": "a line with the same direction as the given line that is not the given line itself (any such "
                     "line is right)",
            "check": lambda result, line: _parallel(result, line) and not _on(_seg(result)[0], line),
        },
        "place": {
            "words": "the template laid with one side along the line: that side, from the template's corner, lies on "
                     "the line (anywhere along it)",
            "check": _place,
        },
        "straightedge": {
            "words": "the straightedge laid along the template's other side: the line through the template's corner "
                     "at a right angle to the side lying on the given line",
            "check": _straightedge,
        },
        "slide": {
            "words": "the template slid along the straightedge, its corner kept on the straightedge and its side kept "
                     "at a right angle to it: the side's new place, its corner moved off where it was",
            "check": _slide,
        },
        "draw": {
            "words": "the line drawn along the template's side where it now lies: the line through that side",
            "check": _draw,
        },
    },
}
