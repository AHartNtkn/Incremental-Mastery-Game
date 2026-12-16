"""Grade 4: side_pair_describe's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The shape is given by its corners' points by letter and "polygon_names",
the letters in order around it. A side is named by its two corner letters, in either order ("AD" or "DA"). The
result is [[side, side], relation], the relation "parallel", "perpendicular" or "neither". Any pair of two different
sides with its right relation is right, so the rule checks. The skill's one step is the whole skill, so the
step is checked by the result rule.
"""
import math as _m


def _sides(shape):
    names = shape["polygon_names"]
    return {frozenset((names[i], names[(i + 1) % len(names)])) for i in range(len(names))}


def _relation(shape, s, t):
    pts = shape["points"]
    (a, b), (c, d) = (sorted(s), sorted(t))
    u = (pts[b][0] - pts[a][0], pts[b][1] - pts[a][1])
    v = (pts[d][0] - pts[c][0], pts[d][1] - pts[c][1])
    size = _m.hypot(*u) * _m.hypot(*v)
    cross, dot = u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]
    if abs(cross) <= 0.01 * size:
        return "parallel"
    if abs(dot) <= 0.01 * size:
        return "perpendicular"
    return "neither"


def _check(result, shape):
    (s, t), rel = result
    s, t = frozenset(s), frozenset(t)
    sides = _sides(shape)
    return len(s) == 2 and len(t) == 2 and s != t and s in sides and t in sides and _relation(shape, s, t) == rel


RULES = {
    "side_pair_describe": {
        "result": {
            "words": "two different sides of the polygon, each named by its two corner letters, and whether the lines "
                     "they lie on never meet (parallel), meet at a right angle (perpendicular), or neither",
            "check": _check,
        },
    },
}
