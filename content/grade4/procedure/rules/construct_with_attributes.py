"""Grade 4: construct_with_attributes's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The attributes a shape must have are a record, as the problems give it:
{"sides": 4, "parallel_pairs": 2}, a whole number meaning exactly that many and [">=", n] at least n; equal_sides counts
the sides in the largest group of equal sides (0 when no two are equal).

A drawing is written with points [x, y], segments [[x, y], [x, y]] and a polygon as its corners in order. On plain or
square grid paper x and y are the usual coordinates (on a square grid, grid points are whole-number points). On
triangular grid paper a point is written by its grid steps [i, j]: i along the horizontal grid lines and j along the
grid lines at 60° to them, so [i, j] is at (i + j/2, j × √3/2) and grid points are whole-number [i, j].

A triangle drawn from an angle is written {"angle": its degrees, "sides": [the lengths of the angle's two sides]};
while its third side is not yet drawn, "marks" in place of "sides".

Several drawings are right at each step: each drawing rule says what makes one right ("check").
"""
import itertools as _it
import math as _m
from fractions import Fraction as _F

# --- the shapes there are, to name the most specific kind that fits every shape with given attributes ---


def _shapes():
    out = []
    for es, (r, o) in _it.product((0, 2, 3), ((1, 0), (0, 1), (0, 0))):
        if not (es == 3 and (r or o)):  # an equilateral triangle's angles are all acute
            out.append(dict(sides=3, equal_sides=es, right_angles=r, obtuse_angles=o, parallel_pairs=0))
    quads = []  # (parallel pairs, right angles, obtuse angles, equal sides)
    for es in (0, 2, 3):
        for r, obt in ((0, (1, 2, 3)), (1, (1, 2)), (2, (1,))):
            quads += [(0, r, o, es) for o in obt]
        quads += [(1, 0, o, es) for o in (1, 2)] + [(1, 2, 1, es)]
    quads += [(2, 0, 2, es) for es in (2, 4)] + [(2, 4, 0, es) for es in (2, 4)]
    out += [dict(sides=4, equal_sides=es, right_angles=r, obtuse_angles=o, parallel_pairs=pp)
            for pp, r, o, es in quads]
    return out


_SHAPES = _shapes()


def _fits(shape, attrs):
    for k, v in attrs.items():
        if k not in shape:
            return False
        if isinstance(v, list):
            op, n = v
            if not {">=": shape[k] >= n, "<=": shape[k] <= n}[op]:
                return False
        elif shape[k] != v:
            return False
    return True


_QUAD_NAMES = [("square", {"right_angles": 4, "equal_sides": 4}), ("rectangle", {"right_angles": 4}),
               ("rhombus", {"equal_sides": 4}), ("parallelogram", {"parallel_pairs": 2}),
               ("trapezoid", {"parallel_pairs": [">=", 1]}), ("quadrilateral", {})]
_TRI_ANGLE = [("right", {"right_angles": 1}), ("obtuse", {"obtuse_angles": 1}),
              ("acute", {"right_angles": 0, "obtuse_angles": 0})]
_TRI_SIDES = [("equilateral", {"equal_sides": 3}), ("isosceles", {"equal_sides": [">=", 2]}),
              ("scalene", {"equal_sides": 0})]


def _name(shape):
    """The most specific name that fits every shape with the attributes."""
    fit = [s for s in _SHAPES if _fits(s, shape)]
    if not fit:
        raise ValueError(shape)
    every = lambda attrs: all(_fits(s, attrs) for s in fit)  # noqa: E731
    if shape.get("sides") == 4:
        return next(n for n, a in _QUAD_NAMES if every(a))
    if shape.get("sides") == 3:
        angle = next(((n, a) for n, a in _TRI_ANGLE if every(a)), None)
        sides = next(((n, a) for n, a in _TRI_SIDES if every(a)), None)
        if angle and sides and all(_fits(s, angle[1]) for s in _SHAPES if _fits(s, {"sides": 3, **sides[1]})):
            angle = None  # the side kind already says it (an equilateral triangle is always acute)
        return " ".join([k[0] for k in (angle, sides) if k] + ["triangle"])
    raise ValueError(shape)


# --- measuring drawings ---

def _xy(p, paper):
    """A point as (x, y), y in units of √3/2 on triangular grid paper (_S gives the scale of y² in a length²)."""
    if paper == "triangular grid":
        return _F(p[0]) + _F(p[1]) / 2, _F(p[1])
    return _F(p[0]), _F(p[1])


def _S(paper):
    return _F(3, 4) if paper == "triangular grid" else 1


def _vec(p, q, paper):
    (x1, y1), (x2, y2) = _xy(p, paper), _xy(q, paper)
    return x2 - x1, y2 - y1


def _dot(u, v, paper):
    return u[0] * v[0] + _S(paper) * u[1] * v[1]


def _cross(u, v):
    return u[0] * v[1] - u[1] * v[0]  # zero exactly when parallel, on any paper


def _is_point(v):
    return isinstance(v, list) and len(v) == 2 and all(isinstance(c, (int, float)) and not isinstance(c, bool)
                                                         for c in v)


def _is_seg(v):
    return isinstance(v, list) and len(v) == 2 and all(_is_point(p) for p in v) and v[0] != v[1]


def _on_grid(v, paper):
    pts = v if not _is_point(v) else [v]
    return paper == "plain" or all(isinstance(c, int) for p in pts for c in p)


def _along_grid_line(seg, paper):
    (i1, j1), (i2, j2) = seg
    di, dj = i2 - i1, j2 - j1
    if paper == "square grid":
        return di == 0 or dj == 0
    if paper == "triangular grid":
        return di == 0 or dj == 0 or di == -dj
    return True


def _on_segment(p, seg):
    a, b = seg
    u, w = (b[0] - a[0], b[1] - a[1]), (p[0] - a[0], p[1] - a[1])
    return _cross(u, w) == 0 and 0 <= u[0] * w[0] + u[1] * w[1] <= u[0] ** 2 + u[1] ** 2


def _along_side(seg, side):
    """The segment lies on the side's line and shares more than a point with the side."""
    a, b = side
    u = (b[0] - a[0], b[1] - a[1])
    if any(_cross(u, (p[0] - a[0], p[1] - a[1])) != 0 for p in seg):
        return False
    t = sorted(_F((p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1], u[0] ** 2 + u[1] ** 2) for p in seg)
    return min(t[1], 1) > max(t[0], 0)


def _polygon_attrs(poly, paper):
    n = len(poly)
    sides = [_vec(poly[i], poly[(i + 1) % n], paper) for i in range(n)]
    right = obtuse = 0
    for i in range(n):
        d = _dot(sides[i - 1], sides[i], paper)  # turning from one side to the next: interior angle = 180° - turn
        right += d == 0
        obtuse += d > 0
    lengths = [_dot(s, s, paper) for s in sides]
    group = max(lengths.count(x) for x in lengths)
    parallel = sum(_cross(sides[i], sides[i + 2]) == 0 for i in range(2)) if n == 4 else 0
    return dict(sides=n, equal_sides=group if group > 1 else 0, right_angles=right, obtuse_angles=obtuse,
                parallel_pairs=parallel)


def _triangle_attrs(angle, a, b):
    t = _m.radians(angle)
    c = _m.sqrt(a * a + b * b - 2 * a * b * _m.cos(t))
    ang = [angle, _m.degrees(_m.acos((a * a + c * c - b * b) / (2 * a * c))),
           _m.degrees(_m.acos((b * b + c * c - a * a) / (2 * b * c)))]
    near = lambda x, y: abs(x - y) < 1e-9  # noqa: E731
    lengths = [a, b, c]
    group = max(sum(near(x, y) for y in lengths) for x in lengths)
    return dict(sides=3, equal_sides=group if group > 1 else 0, right_angles=sum(near(x, 90) for x in ang),
                obtuse_angles=sum(x > 90 + 1e-9 for x in ang), parallel_pairs=0)


def _is_simple_quad(poly, paper):
    if not (isinstance(poly, list) and len(poly) == 4 and all(_is_point(p) for p in poly)):
        return False
    if len({tuple(p) for p in poly}) != 4:
        return False
    sides = [_vec(poly[i], poly[(i + 1) % 4], paper) for i in range(4)]
    turns = [_cross(sides[i - 1], sides[i]) for i in range(4)]
    return all(t > 0 for t in turns) or all(t < 0 for t in turns)  # convex, no three corners on a line


def _attrs(drawing, paper):
    if isinstance(drawing, dict):
        return _triangle_attrs(drawing["angle"], *drawing["sides"])
    if paper != "plain" and not _on_grid(drawing, paper):
        raise ValueError(drawing)
    return _polygon_attrs(drawing, paper)


def _result_ok(result, paper, shape):
    drawing, name = result
    if isinstance(drawing, list) and not _is_simple_quad(drawing, paper) and len(drawing) != 3:
        return False
    return _fits(_attrs(drawing, paper), shape) and name == _name(shape)


# --- each drawing step ---

def _first_ok(result, paper, **_):
    return _is_seg(result) and _on_grid(result, paper) and _along_grid_line(result, paper)


def _parallel_ok(result, side, paper="plain", **_):
    if not (_is_seg(result) and _on_grid(result, paper) and _along_grid_line(result, paper)):
        return False
    u, v = _vec(*side, "plain"), _vec(*result, "plain")
    w = _vec(side[0], result[0], "plain")
    return _cross(u, v) == 0 and _cross(u, w) != 0  # parallel, not on the same line


def _join_ok(result, first, second, **_):
    if not _is_seg(result):
        return False
    p, q = result
    return (_on_segment(p, first) and _on_segment(q, second)) or (_on_segment(q, first) and _on_segment(p, second))


def _close_ok(result, marks=(), **segs):
    segs = [v for k, v in segs.items() if k in ("first", "second", "third")]
    if not _is_simple_quad(result, "plain"):
        return False
    sides = [[result[i], result[(i + 1) % 4]] for i in range(4)]
    return all(any(_along_side(s, side) for side in sides) for s in segs) and all(m in result for m in marks)


def _mark_ok(result, third, first, second, **_):
    """result: [the mark on first, the mark on second], each as far from third's end on that line as third is long."""
    if not (isinstance(result, list) and len(result) == 2 and all(_is_point(p) for p in result)):
        return False
    a, d = (third if _on_segment(third[0], first) else third[::-1])
    b, c = result
    n2 = lambda p, q: _dot(_vec(p, q, "plain"), _vec(p, q, "plain"), "plain")  # noqa: E731
    return (_on_segment(b, first) and _on_segment(c, second) and b != a
            and n2(a, b) == n2(a, d) == n2(d, c) and _cross(_vec(a, b, "plain"), _vec(d, c, "plain")) == 0
            and _dot(_vec(a, b, "plain"), _vec(d, c, "plain"), "plain") > 0)


def _angle_ok(result, shape, **_):
    if isinstance(result, bool) or not isinstance(result, (int, float)) or not 0 < result < 180:
        return False
    if shape.get("right_angles"):
        return result == 90
    if shape.get("obtuse_angles"):
        return result > 90
    return result < 90 if shape.get("right_angles") == 0 and shape.get("obtuse_angles") == 0 else True


def _legs_ok(result, angle, shape, **_):
    if set(result) != {"angle", "marks"} or result["angle"] != angle or len(result["marks"]) != 2:
        return False
    a, b = result["marks"]
    return a > 0 and b > 0 and _fits(_triangle_attrs(angle, a, b), shape)


RULES = {
    "construct_with_attributes": {
        "result": {
            "words": "a drawing of a shape that has every one of the attributes (its corners on grid points, on grid "
                     "paper), and the most specific name that fits every shape with those attributes",
            "check": _result_ok,
        },
        "first": {
            "words": "a first side: any segment, along a grid line on grid paper",
            "check": _first_ok,
        },
        "parallel": {
            "words": "a segment parallel to the side drawn, not on its line; along a grid line on grid paper",
            "check": _parallel_ok,
        },
        "join": {
            "words": "a segment from a point of the first segment to a point of the second",
            "check": _join_ok,
        },
        "close": {
            "words": "the four-sided shape the segments drawn close up: each segment drawn lies along one of its "
                     "sides, and each marked point is a corner",
            "check": _close_ok,
        },
        "mark": {
            "words": "a point on each of the two parallel lines, on the same side of the segment across them, each "
                     "as far from where that segment meets its line as the segment is long",
            "check": _mark_ok,
        },
        "parallel_test": {
            "words": "true if the two segments are parallel, false if not",
            "run": lambda a, b: _cross(_vec(*a, "plain"), _vec(*b, "plain")) == 0,
        },
        "angle": {
            "words": "the angle a triangle's first corner is drawn with: 90° where the shape must have a right angle, "
                     "more than 90° where it must have an obtuse angle, less than 90° where every angle must be acute",
            "check": _angle_ok,
        },
        "legs": {
            "words": "lengths marked along the angle's two sides such that the triangle they make has every one of "
                     "the attributes (equal or different sides as the shape needs)",
            "check": _legs_ok,
        },
        "join_ends": {
            "words": "the triangle made by joining the two marked ends",
            "run": lambda marked: {"angle": marked["angle"], "sides": marked["marks"]},
        },
        "name": {
            "words": "the most specific name that fits every shape with those attributes",
            "run": lambda shape: _name(shape),
        },
    },
}
