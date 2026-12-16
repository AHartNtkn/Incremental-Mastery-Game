"""Grade 4: name_drawn_shape's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A drawn shape is {"polygon": its corners [x, y] in order} or
{"polygons": several polygons drawn side by side, which make the shape together}; coordinates are as drawn, so
lengths and angles are compared to within a hundredth of their size. An attribute is a record of what it says:
{"sides": how many}, {"equal_sides": true}, {"parallel_pairs": how many}, {"right_angles": how many},
{"equal_acute_angles": true}, {"equal_obtuse_angles": true}. A name is a string ("quadrilateral", "rhombus").
"""
import math

_TOL = 0.01


def _outline(shape):
    """The shape's corners in order around its outline, with corners on a straight side left out."""
    if "polygon" in shape:
        pts = [tuple(p) for p in shape["polygon"]]
    else:
        edges = {}
        for poly in shape["polygons"]:
            for i in range(len(poly)):
                e = frozenset([tuple(poly[i]), tuple(poly[(i + 1) % len(poly)])])
                edges[e] = edges.get(e, 0) + 1
        outer = [tuple(e) for e, n in edges.items() if n == 1]  # sides shared by two pieces are inside the shape
        pts = [outer[0][0], outer[0][1]]
        outer = outer[1:]
        while outer:
            nxt = next(e for e in outer if pts[-1] in e)
            outer.remove(nxt)
            pts.append(nxt[1] if nxt[0] == pts[-1] else nxt[0])
        pts = pts[:-1]
    out = []
    for i, p in enumerate(pts):
        a, c = pts[i - 1], pts[(i + 1) % len(pts)]
        if abs(_cross((p[0] - a[0], p[1] - a[1]), (c[0] - p[0], c[1] - p[1]))) > _TOL * _len(a, p) * _len(p, c):
            out.append(p)
    return out


def _cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def _len(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def _close(a, b):
    return abs(a - b) <= _TOL * max(abs(a), abs(b), 1e-9)


def _sides(pts):
    return [(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]


def _angles(pts):
    """Each corner's angle inside the shape, in degrees."""
    n, out = len(pts), []
    area2 = sum(_cross(pts[i], pts[(i + 1) % n]) for i in range(n))
    for i in range(n):
        a, p, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        u, v = (a[0] - p[0], a[1] - p[1]), (c[0] - p[0], c[1] - p[1])
        ang = math.degrees(math.atan2(abs(_cross(u, v)), u[0] * v[0] + u[1] * v[1]))
        turn = _cross((p[0] - a[0], p[1] - a[1]), (c[0] - p[0], c[1] - p[1]))
        out.append(ang if turn * area2 > 0 else 360 - ang)
    return out


def _parallel_pairs(pts):
    ss = _sides(pts)
    n = 0
    for i in range(len(ss)):
        for j in range(i + 1, len(ss)):
            u = (ss[i][1][0] - ss[i][0][0], ss[i][1][1] - ss[i][0][1])
            v = (ss[j][1][0] - ss[j][0][0], ss[j][1][1] - ss[j][0][1])
            if abs(_cross(u, v)) <= _TOL * math.hypot(*u) * math.hypot(*v):
                n += 1
    return n


def _all_equal(xs):
    return len(xs) > 1 and all(_close(x, xs[0]) for x in xs)


def _facts(shape):
    """Every attribute this rule knows, measured on the drawn shape."""
    pts = _outline(shape)
    lens = [_len(p, q) for p, q in _sides(pts)]
    angs = _angles(pts)
    acute = [a for a in angs if a < 90 - _TOL * 90]
    obtuse = [a for a in angs if 90 + _TOL * 90 < a < 180]
    return {
        "sides": len(pts),
        "equal_sides": _all_equal(lens),
        "parallel_pairs": _parallel_pairs(pts),
        "right_angles": sum(1 for a in angs if _close(a, 90)),
        "equal_acute_angles": _all_equal(acute),
        "equal_obtuse_angles": _all_equal(obtuse),
    }


def _name(attributes):
    """The most specific name the attributes show."""
    a = attributes
    sides = a.get("sides")
    pairs = a.get("parallel_pairs")
    right = a.get("right_angles")
    if sides == 3:
        return "equilateral triangle" if a.get("equal_sides") else "triangle"
    if sides not in (None, 4):
        return {5: "pentagon", 6: "hexagon", 8: "octagon"}.get(sides, "polygon")
    if a.get("equal_sides"):  # four equal sides make a rhombus, and a rhombus with a right angle is a square
        return "square" if right else "rhombus"
    if pairs == 2:
        return "rectangle" if right else "parallelogram"
    if pairs == 1:
        return "trapezoid"
    if sides == 4:
        return "quadrilateral"
    raise ValueError(attributes)


def _fits(name, f):
    """Whether a name, specific or not, fits a shape with facts f."""
    four = f["sides"] == 4
    para = four and f["parallel_pairs"] == 2
    return {
        "polygon": True,
        "triangle": f["sides"] == 3,
        "equilateral triangle": f["sides"] == 3 and f["equal_sides"],
        "quadrilateral": four,
        "trapezoid": four and f["parallel_pairs"] >= 1,
        "parallelogram": para,
        "rectangle": para and f["right_angles"] == 4,
        "rhombus": four and f["equal_sides"],
        "square": four and f["equal_sides"] and f["right_angles"] == 4,
    }.get(name, False)


def _attribute_holds(record, f):
    return isinstance(record, dict) and bool(record) and all(k in f and f[k] == v for k, v in record.items())


def _attribute(result, shape):
    return _attribute_holds(result, _facts(shape))


def _result(result, shape, facts=None):
    """The answer: attributes of the shape and names that fit it, the most specific name last."""
    f = _facts(shape)
    items = result if isinstance(result, list) else [result]
    if not items or items[-1] != _name(f):
        return False
    return all(_fits(i, f) if isinstance(i, str) else _attribute_holds(i, f) for i in items[:-1])


RULES = {
    "name_drawn_shape": {
        "result": {
            "words": "the most specific name that fits the drawn shape, after any attributes of it that show the "
                     "name and any less specific names that also fit",
            "check": _result,
        },
        "attribute": {
            "words": "an attribute of the drawn shape, measured on it: how many sides, whether its sides are all "
                     "equal, how many pairs of its sides are parallel, how many of its angles are right angles, "
                     "whether its acute (or obtuse) angles are all equal",
            "check": _attribute,
        },
        "name": {
            "words": "the most specific name the attributes show: three sides a triangle; four sides a "
                     "quadrilateral, with one pair of parallel sides a trapezoid, with two a parallelogram, with "
                     "two and right angles a rectangle; four equal sides a rhombus, and with right angles a square",
            "run": _name,
        },
    },
}
