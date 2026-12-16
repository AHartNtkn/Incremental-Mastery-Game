"""Grade 4: shapes_of_kind's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Shapes are given by name, each as {"polygon": its corners in order}.
Whether one shape is of the kind is true or false; the result is the names of the shapes of the kind, in any order
([] when none is). A kind is told from the drawing's angles, side lengths and parallel sides, each compared to within
a small part of the shape's size, since a drawing is only nearly exact. A trapezoid has at least one pair of parallel
sides.
"""
import math as _m

_ANG = 1.0    # degrees within which two angles count as equal
_LEN = 0.01   # part of the shape's size within which two lengths count as equal


def _measures(polygon):
    pts = [tuple(map(float, p)) for p in polygon]
    n = len(pts)
    sides = [_m.dist(pts[i], pts[(i + 1) % n]) for i in range(n)]
    vecs = [(pts[(i + 1) % n][0] - pts[i][0], pts[(i + 1) % n][1] - pts[i][1]) for i in range(n)]
    angles = []
    for i in range(n):
        a, b = vecs[i - 1], vecs[i]
        u, v = (-a[0], -a[1]), b
        c = (u[0] * v[0] + u[1] * v[1]) / (_m.hypot(*u) * _m.hypot(*v))
        angles.append(_m.degrees(_m.acos(max(-1.0, min(1.0, c)))))
    size = max(sides)
    return sides, vecs, angles, size


def _parallel(u, v):
    return abs(u[0] * v[1] - u[1] * v[0]) <= _m.sin(_m.radians(_ANG)) * _m.hypot(*u) * _m.hypot(*v)


def _is(shape, of):
    sides, vecs, angles, size = _measures(shape["polygon"])
    n = len(sides)
    eq = lambda x, y: abs(x - y) <= _LEN * size
    right = lambda a: abs(a - 90) <= _ANG
    n_equal = max(sum(eq(s, t) for t in sides) for s in sides)
    pairs = [_parallel(vecs[0], vecs[2]), _parallel(vecs[1], vecs[3])] if n == 4 else []
    kinds = {
        "triangle": n == 3,
        "equilateral triangle": n == 3 and n_equal == 3,
        "isosceles triangle": n == 3 and n_equal >= 2,
        "scalene triangle": n == 3 and n_equal == 1,
        "right triangle": n == 3 and any(right(a) for a in angles),
        "acute triangle": n == 3 and all(a < 90 - _ANG for a in angles),
        "obtuse triangle": n == 3 and any(a > 90 + _ANG for a in angles),
        "quadrilateral": n == 4,
        "trapezoid": n == 4 and any(pairs),
        "parallelogram": n == 4 and all(pairs),
        "rhombus": n == 4 and n_equal == 4,
        "rectangle": n == 4 and all(right(a) for a in angles),
        "square": n == 4 and n_equal == 4 and all(right(a) for a in angles),
        "pentagon": n == 5, "hexagon": n == 6, "octagon": n == 8,
    }
    if of not in kinds:
        raise ValueError(of)
    return kinds[of]


RULES = {
    "shapes_of_kind": {
        "result": {
            "words": "the names of every shape that is of the kind, each once, in any order (none, if no shape is)",
            "run": lambda shapes, of: sorted(name for name, s in shapes.items() if _is(s, of)),
            "same": sorted,
        },
        "test": {
            "words": "whether one shape is of the kind: whether its number of sides, its angles, its side lengths "
                     "and its parallel sides are all as the kind needs",
            "run": _is,
        },
        "collect": {
            "words": "the names of the shapes found to be of the kind",
            "run": lambda tests: sorted(name for name, yes in tests.items() if yes),
            "same": sorted,
        },
    },
}
