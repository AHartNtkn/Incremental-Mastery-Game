"""Grade 4: shape_possible's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A condition on a shape's angles is a record of how many of its angles
are of each kind, {"acute_angles": 3}, {"obtuse_angles": 1, "right_angles": 1}; a kind it doesn't name is left
free. The angles a kind of shape fixes are the same record with every kind of angle the kind fixes, 0 included.
Whether a shape can meet the condition is true or false. A triangle is drawn as its three corners, [x, y] each; two
angles drawn at the two ends of one side are written by kind, "acute", "right" or "obtuse". Shapes are simple and
convex.
"""
import math as _m

_KEYS = ("acute_angles", "right_angles", "obtuse_angles")
_SIDES = {"triangle": 3, "quadrilateral": 4, "pentagon": 5, "hexagon": 6, "octagon": 8}


def _feasible(n, a, r, o):
    """Whether a convex n-gon can have a acute, r right and o obtuse angles (every angle less than 180)."""
    rest = (n - 2) * 180 - 90 * r
    if a + o == 0:
        return rest == 0
    return 90 * o < rest < 90 * a + 180 * o


def _combos(shape):
    """Every (acute, right, obtuse) count some shape of the kind has."""
    fixed = {
        "equilateral triangle": [(3, 0, 0)], "acute triangle": [(3, 0, 0)], "right triangle": [(2, 1, 0)],
        "obtuse triangle": [(2, 0, 1)], "rectangle": [(0, 4, 0)], "square": [(0, 4, 0)],
        "parallelogram": [(2, 0, 2), (0, 4, 0)], "rhombus": [(2, 0, 2), (0, 4, 0)],
        "trapezoid": [(2, 0, 2), (1, 2, 1), (0, 4, 0)],
    }
    if shape in fixed:
        return fixed[shape]
    general = {"isosceles triangle": "triangle", "scalene triangle": "triangle"}.get(shape, shape)
    n = _SIDES[general]
    return [(a, r, n - a - r) for a in range(n + 1) for r in range(n + 1 - a) if _feasible(n, a, r, n - a - r)]


def _meets(combo, condition):
    return all(combo[_KEYS.index(k)] == v for k, v in condition.items())


def _possible(shape, condition):
    if not set(condition) <= set(_KEYS):
        raise ValueError(condition)
    return any(_meets(c, condition) for c in _combos(shape))


def _kind_angles(shape):
    combos = _combos(shape)
    return {k: combos[0][i] for i, k in enumerate(_KEYS) if len({c[i] for c in combos}) == 1}


def _fits(condition, kind_angles=None, shape=None):
    if shape is not None:
        return _possible(shape, condition)
    return all(kind_angles.get(k, v) == v for k, v in condition.items())


def _sketch(condition):
    ends = ["obtuse"] * condition.get("obtuse_angles", 0) + ["right"] * condition.get("right_angles", 0)
    if len(ends) < 2:
        raise ValueError("fewer than two angles that aren't acute")
    return ends[:2]


def _angle_kind(a):
    return "right" if abs(a - 90) <= 1 else "acute" if a < 90 else "obtuse"


def _triangle_check(pts, shape, condition):
    if not isinstance(pts, list) or len(pts) != 3:
        return False
    p = [tuple(map(float, q)) for q in pts]
    sides = [_m.dist(p[i], p[(i + 1) % 3]) for i in range(3)]
    if min(sides) <= 0 or max(sides) >= sum(sides) - max(sides):
        return False
    angles = []
    for i in range(3):
        u = (p[i - 1][0] - p[i][0], p[i - 1][1] - p[i][1])
        v = (p[(i + 1) % 3][0] - p[i][0], p[(i + 1) % 3][1] - p[i][1])
        c = (u[0] * v[0] + u[1] * v[1]) / (_m.hypot(*u) * _m.hypot(*v))
        angles.append(_m.degrees(_m.acos(max(-1.0, min(1.0, c)))))
    kinds = [_angle_kind(a) for a in angles]
    combo = tuple(kinds.count(k) for k in ("acute", "right", "obtuse"))
    eq = max(sum(abs(s - t) <= 0.01 * max(sides) for t in sides) for s in sides)
    of_kind = {"triangle": True, "equilateral triangle": eq == 3, "isosceles triangle": eq >= 2,
               "scalene triangle": eq == 1, "acute triangle": combo == (3, 0, 0),
               "right triangle": combo[1] == 1, "obtuse triangle": combo[2] == 1}
    return of_kind[shape] and _meets(combo, condition)


RULES = {
    "shape_possible": {
        "result": {
            "words": "whether some shape of the kind has the condition's angles: true if a shape of that kind can have "
                     "that many angles of each kind the condition names, false if none can",
            "run": _possible,
        },
        "kind_angles": {
            "words": "how many angles of each kind every shape of the kind has, for each kind of angle the kind fixes",
            "run": _kind_angles,
        },
        "fits": {
            "words": "whether the condition can hold along with what the kind fixes: false if the condition asks for "
                     "a different number of some kind of angle than every shape of the kind has",
            "run": _fits,
        },
        "sketch": {
            "words": "two of the condition's angles that aren't acute, drawn at the two ends of one side",
            "run": _sketch,
            "same": sorted,
        },
        "closes": {
            "words": "whether the two sides drawn from the ends of one side, at the angles drawn there, can meet and "
                     "close a triangle: they can only if one of those angles is acute; with neither acute they run "
                     "side by side or lean apart",
            "run": lambda ends: "acute" in ends,
        },
        "example": {
            "words": "a triangle of the kind that has the condition's angles, drawn as its three corners",
            "check": lambda result, shape, condition: _triangle_check(result, shape, condition),
        },
        "found": {
            "words": "true once a shape of the kind with the condition's angles has been drawn",
            "run": lambda example: bool(example),
        },
        "conclude": {
            "words": "the answer from the reasons found: false if any of them shows the kind can't meet the condition",
            "run": lambda **reasons: all(v for v in reasons.values() if isinstance(v, bool)),
        },
    },
}
