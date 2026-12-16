"""Grade 4: draw_named's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A figure drawn through labelled points is written the way the problems'
`figure` givens write one: {"segments": [...], "rays": [...], "lines": [...]}, each figure by the labels of two of
its points ("AB"), a ray's endpoint first; an angle drawn is its two rays. A name in symbols is written with its
mark before the letters, the way the problems write an angle "∠ABC": "‾AB" a segment, "→AB" a ray, "↔AB" a line.
"""

_DRAWN = {"segment": "segments", "ray": "rays", "line": "lines"}
_MARK = {"segments": "‾", "rays": "→", "lines": "↔"}


def _draw(figure, points):
    if figure == "angle":
        a, v, b = points
        return {"rays": [v + a, v + b]}
    p, q = points
    return {_DRAWN[figure]: [p + q]}


def _extend(drawn, figure):
    (s,), = drawn.values()
    if list(drawn) != ["segments"] or figure not in ("ray", "line"):
        raise ValueError("not a segment to extend")
    return {_DRAWN[figure]: [s]}


def _name(drawn):
    if list(drawn) == ["rays"] and len(drawn["rays"]) == 2:
        r1, r2 = drawn["rays"]
        if r1[0] != r2[0]:
            raise ValueError("the rays don't share an endpoint")
        return "∠" + r1[1] + r1[0] + r2[1]
    (kind, (f,)), = drawn.items()
    return _MARK[kind] + f


def _same_name(v):
    """A segment or line is named from either end, an angle from either outer point; a ray only from its endpoint."""
    if v.startswith("∠"):
        a, m, b = v[1:]
        return "∠" + min(a, b) + m + max(a, b)
    if v[0] in "‾↔":
        return v[0] + "".join(sorted(v[1:]))
    return v


def _same_drawn(v):
    out = {}
    for kind, fs in v.items():
        out[kind] = sorted("".join(sorted(f)) if kind != "rays" else f for f in fs)
    return out


def _mark(result, points):
    return (isinstance(result, list) and result and len(set(result)) == len(result)
            and all(p in points for p in result))


RULES = {
    "draw_named": {
        "result": {
            "words": "the figure drawn through the labelled points (a segment between them, a ray from the first "
                     "through the second, a line through both, or an angle of two rays from the middle point through "
                     "the other two), and its name in symbols",
            "run": lambda figure, points: [_draw(figure, points), _name(_draw(figure, points))],
            "same": lambda v: [_same_drawn(v[0]), _same_name(v[1])],
        },
        "mark": {
            "words": "the labelled points not yet on the page, marked (no three in a line)",
            "check": _mark,
        },
        "draw": {
            "words": "the figure drawn with a straightedge through the labelled points: a segment between them, a ray "
                     "from the first through the second and on past it, or for an angle two rays from the middle "
                     "point through the other two",
            "run": _draw,
            "same": _same_drawn,
        },
        "join": {
            "words": "the segment joining two points",
            "run": lambda points: {"segments": [points[0] + points[1]]},
            "same": _same_drawn,
        },
        "extend": {
            "words": "a segment extended to the figure wanted: past both ends for a line, past the second point for a "
                     "ray",
            "run": _extend,
            "same": _same_drawn,
        },
        "name": {
            "words": "the drawn figure's name in symbols: its mark (‾ segment, → ray, ↔ line, ∠ angle) and the labels "
                     "of its points, a ray's endpoint first and an angle's shared endpoint in the middle",
            "run": _name,
            "same": _same_name,
        },
    },
}
