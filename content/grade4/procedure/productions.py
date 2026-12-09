"""Grade 4: the registered productions (the published signature, note 15 §7.10 item 3).

Every step of a stored worked solution applies exactly one of these
(§7.16 rule 12). A production is keyed by its role, the sorts of its
inputs and the sort of its result; values enter a key only through a
declared finite class (the place of a digit, the option a decision picks).
A decision whose production computes its option is keyed by its goal,
feature and option set (note 77; §7.9 rule 3): the option picked is its
result, and its `run` computes the option the feature settles, so a wrong
pick fails the step check. (Formerly keyed by the option picked under
§7.15 item 13, which now governs only picks among rival productions and
choices among admitted methods.)

Base: what every player the course is for can already do, kept as small
as possible (P "Where the graph starts"): moving a value, unchanged, to
another place on the display (`copy`) and writing the parts of an answer
already reached in the answer boxes (`ans.state`; the gesture is a field,
LOG item 80). Each carries `base`, its reason. Every other production,
the number facts included, is a skill.

Givens that are pictures (shapes cut into parts, a scale, a number line, a
figure of rays, a protractor reading) are displayed objects, not numbers:
what a learner counts or reads off them is a step (`cnt.*`, `line.*`,
`ang.*`). A story is displayed as its text, with its quantities; which operation a
clause states, read as a relation with its known quantities in place
(`rel.*`) and what to do with a remainder (`rem.*`) are steps. The method,
where two are taught (`meth.*`), is written as a step and kept only where a
learner can choose wrong (note 140; `tools/build.py` free_choices).

Revised after the first trace review (the first trace review).
"""
import itertools
from fractions import Fraction as _F


def _figure_name(f):
    """The name of a figure drawn as {rays, endpoints, common_endpoint}: a point is one endpoint alone,
    a line segment two endpoints, a line neither, a ray one ray from an endpoint, an angle two rays from one
    shared endpoint; None for any other drawing."""
    r, e = f.get("rays", 0), f.get("endpoints", 1 if f.get("rays") else 0)
    if r == 2 and f.get("common_endpoint"):
        return "angle"
    if r == 1:
        return "ray"
    if r == 0:
        return {0: "line", 1: "point", 2: "line segment"}.get(e)
    return None


# how many of the smaller unit make one of the larger, for each pair a grade 4 learner is told outright; any other
# pair of units of one kind is reached through these, one pair at a time
_UNIT_FACTOR = {("km", "m"): 1000, ("m", "cm"): 100, ("cm", "mm"): 10, ("kg", "g"): 1000, ("L", "mL"): 1000,
                ("mi", "ft"): 5280, ("yd", "ft"): 3, ("ft", "in"): 12, ("lb", "oz"): 16,
                ("gal", "qt"): 4, ("qt", "pt"): 2, ("pt", "c"): 2,
                ("week", "day"): 7, ("day", "h"): 24, ("h", "min"): 60, ("min", "s"): 60, ("nickel", "penny"): 5}



# ---- what a learner sees in a drawing: angles judged against a right angle (a square corner), within the
# drawing's accuracy (3°, the collector's check of every marked right angle)
SEEN = 3


def _deg(o, a, b):
    """The angle at o between rays o→a and o→b, in degrees (0 to 180)."""
    import math
    v1, v2 = (a[0] - o[0], a[1] - o[1]), (b[0] - o[0], b[1] - o[1])
    c = (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def _corner(poly, i):
    """The angle inside a polygon at its vertex i."""
    n = len(poly)
    p, o, q = poly[i - 1], poly[i], poly[(i + 1) % n]
    d = _deg(o, p, q)
    area = sum(poly[k][0] * poly[(k + 1) % n][1] - poly[(k + 1) % n][0] * poly[k][1] for k in range(n))
    cross = (o[0] - p[0]) * (q[1] - o[1]) - (o[1] - p[1]) * (q[0] - o[0])
    return d if cross * area >= 0 else 360 - d


def _kind(d):
    """acute, right, obtuse, straight or reflex, a measure judged as a learner sees it."""
    if abs(d - 90) <= SEEN:
        return "right"
    if abs(d - 180) <= SEEN:
        return "straight"
    return "acute" if d < 90 else "obtuse" if d < 180 else "reflex"


def _kind_exact(d):
    return "right" if d == 90 else "straight" if d == 180 else "acute" if 0 < d < 90 else "obtuse" if 90 < d < 180 else None


def _named_angle(fig, name):
    """The angle a drawing's three named points name: its vertex the middle letter."""
    pts = fig["points"]
    a, o, b = (pts[c] for c in name)
    if "polygon_names" in fig:
        order = fig["polygon_names"]
        poly = [pts[c] for c in order]
        i = order.index(name[1])
        if {order[i - 1], order[(i + 1) % len(order)]} == {name[0], name[2]}:
            return _corner(poly, i)
    return _deg(o, a, b)


def _is_angle(f):
    """Two rays, or two segments, from one shared endpoint, and nothing else."""
    if set(f) - {"rays", "segments"}:
        return False
    sides = f.get("rays", []) + f.get("segments", [])
    if len(sides) != 2:
        return False
    ends = [tuple(map(tuple, s)) for s in sides]
    return bool({ends[0][0], *([ends[0][1]] if "segments" in f else [])} & {ends[1][0], *([ends[1][1]] if "segments" in f else [])})


def _clock(s):
    h, m = s.split(":")
    return int(h), int(m)



def _pts(f):
    """Every drawn point of a figure (vertices, path and curve points, segment ends) and its edges as index pairs."""
    pts, edges = [], []
    def add(seq, closed):
        k = len(pts)
        pts.extend(tuple(map(float, q)) for q in seq)
        n = len(seq)
        edges.extend((k + i, k + (i + 1) % n) for i in range(n if closed else n - 1))
    if "polygon" in f:
        add(f["polygon"], True)
    for poly in f.get("polygons", []):
        add(poly, True)
    for key in ("paths", "curves", "segments"):
        for seq in f.get(key, []):
            add(seq, False)
    if "path" in f:
        add(f["path"], False)
    return pts, edges


def _reflect(q, a, b):
    (x, y), (x1, y1), (x2, y2) = q, a, b
    dx, dy = x2 - x1, y2 - y1
    t = ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)
    fx, fy = x1 + t * dx, y1 + t * dy
    return (2 * fx - x, 2 * fy - y)


def _sym_about(f, a, b):
    """Whether folding the figure on the line through a and b puts it on itself, as a learner judges a fold:
    every drawn edge lands on a drawn edge."""
    import math
    pts, edges = _pts(f)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    tol = 0.03 * math.hypot(max(xs) - min(xs), max(ys) - min(ys))
    near = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1]) <= tol
    segs = [(pts[i], pts[j]) for i, j in edges]
    for p, q in segs:
        p2, q2 = _reflect(p, a, b), _reflect(q, a, b)
        if not any((near(p2, r) and near(q2, s_)) or (near(p2, s_) and near(q2, r)) for r, s_ in segs):
            return False
    return True


def _sym_lines(f):
    """The figure's lines of symmetry, each as two points on it (rounded); "many" for a circle."""
    import math
    if "circle" in f:
        return "many"
    pts, _ = _pts(f)
    n = len(pts)
    cx, cy = sum(q[0] for q in pts) / n, sum(q[1] for q in pts) / n
    cands = []
    for i in range(n):
        if math.hypot(pts[i][0] - cx, pts[i][1] - cy) > 1e-9:
            cands.append(((cx, cy), pts[i]))
        for j in range(i + 1, n):
            mx, my = (pts[i][0] + pts[j][0]) / 2, (pts[i][1] + pts[j][1]) / 2
            dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
            if math.hypot(dx, dy) < 1e-9:
                continue
            cands.append(((mx, my), (mx - dy, my + dx)))
            if math.hypot(mx - cx, my - cy) > 1e-9:
                cands.append(((cx, cy), (mx, my)))
    out = []
    for a, b in cands:
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 180
        if any(abs((ang - o) % 180) < 2 or abs((ang - o) % 180) > 178 for o, _ in out):
            continue
        if _sym_about(f, a, b):
            out.append((ang, (a, b)))
    return [[[round(a[0], 1), round(a[1], 1)], [round(b[0], 1), round(b[1], 1)]] for _, (a, b) in sorted(out)]


def _sides(poly):
    n = len(poly)
    return [(poly[i], poly[(i + 1) % n]) for i in range(n)]


def _dir(s):
    import math
    return math.degrees(math.atan2(s[1][1] - s[0][1], s[1][0] - s[0][0])) % 180


def _rel_seen(s1, s2):
    d = abs(_dir(s1) - _dir(s2)) % 180
    d = min(d, 180 - d)
    return "parallel" if d <= SEEN else "perpendicular" if abs(d - 90) <= SEEN else "neither"


def _pairs_seen(poly, rel):
    S = _sides(poly)
    return sum(_rel_seen(S[i], S[j]) == rel for i in range(len(S)) for j in range(i + 1, len(S)))


def _len(s):
    import math
    return math.hypot(s[1][0] - s[0][0], s[1][1] - s[0][1])


def _all_equal_seen(poly):
    L = [_len(s) for s in _sides(poly)]
    return max(L) - min(L) <= 0.03 * max(L)


# a named kind of shape: the attributes that define it, each with the test it must pass
KIND_DEF = {
    "triangle": [("sides", lambda x: x == 3)],
    "right_triangle": [("sides", lambda x: x == 3), ("right", lambda x: x == 1)],
    "acute_triangle": [("sides", lambda x: x == 3), ("acute", lambda x: x == 3)],
    "obtuse_triangle": [("sides", lambda x: x == 3), ("obtuse", lambda x: x == 1)],
    "quadrilateral": [("sides", lambda x: x == 4)],
    "rectangle": [("sides", lambda x: x == 4), ("right", lambda x: x == 4)],
    "square": [("sides", lambda x: x == 4), ("right", lambda x: x == 4), ("equal", lambda x: x is True)],
    "rhombus": [("sides", lambda x: x == 4), ("equal", lambda x: x is True)],
    "parallelogram": [("sides", lambda x: x == 4), ("parallel", lambda x: x == 2)],
    "trapezoid": [("sides", lambda x: x == 4), ("parallel", lambda x: x >= 1)],
    "pentagon": [("sides", lambda x: x == 5)], "hexagon": [("sides", lambda x: x == 6)], "octagon": [("sides", lambda x: x == 8)],
}


def _is_kind(v):
    preds = KIND_DEF[v[0]]
    return len(v) - 1 == len(preds) and all(p(x) for (_, p), x in zip(preds, v[1:]))


def _attr(poly, a):
    if a == "sides":
        return len(poly)
    if a in ("right", "acute", "obtuse"):
        return sum(_kind(_corner(poly, i)) == a for i in range(len(poly)))
    if a == "equal":
        return _all_equal_seen(poly)
    if a == "parallel":
        return _pairs_seen(poly, "parallel")
    raise KeyError(a)


def _kind_of_shape(poly, kind):
    vals = []
    for a, p in KIND_DEF[kind]:
        vals.append(_attr(poly, a))
        if not p(vals[-1]):
            break
    return _is_kind([kind, *vals])



def _attrs_ok(poly, want):
    """Whether a polygon has the attribute counts asked: {attribute: count or [op, count]}."""
    import operator
    ops = {">": operator.gt, ">=": operator.ge, "<": operator.lt, "<=": operator.le, "=": operator.eq}
    for a, c in want.items():
        x = _shape_attr({"polygon": poly}, a)
        op, n = (c[0], c[1]) if isinstance(c, list) else ("=", c)
        if x == "many":
            if op in ("<", "<=", "="):
                return False
            continue
        if not ops[op](x, n):
            return False
    return True


def _shape_attr(f, a):
    """An attribute count of a drawn figure: sides, right/acute/obtuse angles, parallel or perpendicular side
    pairs, lines of symmetry."""
    if a == "symmetry_lines":
        L = _sym_lines(f)
        return L if L == "many" else len(L)
    if "polygon" not in f:
        return 0
    poly = f["polygon"]
    if a == "sides":
        return len(poly)
    if a.endswith("_angles"):
        return _attr(poly, a[:-7])
    if a in ("parallel_pairs", "perpendicular_pairs"):
        return _pairs_seen(poly, a[:-6])
    raise KeyError(a)


def _grid_polygon(n, test, size=4):
    """The first convex polygon with n corners on the points of a size-by-size grid that passes `test`, searching
    corners in order (smallest grid points first)."""
    import itertools, math
    pts = [(x, y) for y in range(size + 1) for x in range(size + 1)]
    for combo in itertools.combinations(pts, n):
        cx, cy = sum(p[0] for p in combo) / n, sum(p[1] for p in combo) / n
        poly = sorted(combo, key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
        ok = True
        for i in range(n):
            a, b, c = poly[i - 1], poly[i], poly[(i + 1) % n]
            if (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) <= 0:
                ok = False
                break
        if ok and test([list(p) for p in poly]):
            return [list(p) for p in poly]
    return None


_SIDES_OF = {"triangle": 3, "right_triangle": 3, "acute_triangle": 3, "obtuse_triangle": 3, "quadrilateral": 4,
             "rectangle": 4, "square": 4, "rhombus": 4, "parallelogram": 4, "trapezoid": 4, "pentagon": 5, "hexagon": 6, "octagon": 8}


# the named kinds just inside each kind: a shape drawn for a kind is of none of them, so the kind is the most
# exact name it has (a rectangle drawn is not a square)
_INSIDE = {"rectangle": ["square"], "rhombus": ["square"], "parallelogram": ["rectangle", "rhombus"],
           "trapezoid": ["parallelogram"], "quadrilateral": ["trapezoid"]}


def _draw_kind(kind):
    return _grid_polygon(_SIDES_OF[kind], lambda poly: _kind_of_shape(poly, kind) and not any(_kind_of_shape(poly, k) for k in _INSIDE.get(kind, [])),
                         size=4 if _SIDES_OF[kind] < 8 else 6)


def _draw_with(want):
    return _grid_polygon(want["sides"], lambda poly: _attrs_ok(poly, {k: v for k, v in want.items() if k != "sides"}), size=4)


def _merge(segs):
    """A drawing of segments as its maximal segments: overlapping or touching segments on one line are one."""
    from fractions import Fraction as Fr
    out = []
    for s in segs:
        out.append(sorted([tuple(map(Fr, s[0])), tuple(map(Fr, s[1]))]))
    changed = True
    while changed:
        changed = False
        for i in range(len(out)):
            for j in range(i + 1, len(out)):
                (a, b), (c, d) = out[i], out[j]
                cross = lambda o, p, q: (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])
                if cross(a, b, c) == 0 and cross(a, b, d) == 0 and not (b < c or d < a):
                    out[i] = [min(a, c), max(b, d)]
                    del out[j]
                    changed = True
                    break
            if changed:
                break
    return sorted([[list(map(lambda x: int(x) if x.denominator == 1 else float(x), p)) for p in s] for s in out])


def _sym_count(segs):
    L = _sym_lines({"segments": segs})
    return L if L == "many" else len(L)


def _complete_sym(segs, k):
    """Given segments, a figure containing them with exactly k lines of symmetry, by the fewest moves: each move
    either adds the mirror image of the whole drawing across a grid line (vertical or horizontal, through a
    grid point or halfway between), or adds one grid segment of length 1 at an end of the drawing."""
    import itertools
    start = _merge(segs)
    xs = [p[0] for s in start for p in s]
    ys = [p[1] for s in start for p in s]
    axes = [((c / 2, 0), (c / 2, 1)) for c in range(2 * min(xs), 2 * max(xs) + 1)] + \
           [((0, c / 2), (1, c / 2)) for c in range(2 * min(ys), 2 * max(ys) + 1)]
    ends = sorted({tuple(p) for s in start for p in s})
    def moves(d):
        for a, b in axes:
            yield _merge(d + [[list(_reflect(p, a, b)) for p in s] for s in d])
        for (x, y) in ends:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yield _merge(d + [[[x, y], [x + dx, y + dy]]])
    frontier = [start]
    for depth in range(3):
        for d in frontier:
            if _sym_count(d) == k:
                return d
        frontier = [m for d in frontier for m in moves(d)]
    return None


def _simple(poly):
    """Whether a polygon's sides cross nowhere but at shared corners, and no three corners in a row are on one line."""
    n = len(poly)
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    for i in range(n):
        if cr(poly[i - 1], poly[i], poly[(i + 1) % n]) == 0:
            return False
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            c, d = poly[j], poly[(j + 1) % n]
            if cr(a, b, c) * cr(a, b, d) < 0 and cr(c, d, a) * cr(c, d, b) < 0:
                return False
    return True


def _possible(kind, cond):
    """Whether a shape of a named kind can have the attribute counts asked: a convex or other simple polygon of
    that kind with them, on a 4-by-4 grid of points."""
    import itertools
    n = _SIDES_OF[kind]
    pts = [(x, y) for y in range(5) for x in range(5)]
    for combo in itertools.combinations(pts, n):
        for rest in itertools.permutations(combo[1:]):
            if rest[0] > rest[-1]:
                continue
            poly = [list(combo[0]), *map(list, rest)]
            if _simple(poly) and _kind_of_shape(poly, kind) and _attrs_ok(poly, cond):
                return True
    return False


def _all_sides(f):
    """Every side of a drawn shape, or of each polygon of a drawing of several, in order."""
    if "path" in f:
        return [(f["path"][i], f["path"][i + 1]) for i in range(len(f["path"]) - 1)]
    polys = [f["polygon"]] if "polygon" in f else f.get("polygons", [])
    return [sd for poly in polys for sd in _sides(poly)]


def _best_axes(f, k):
    """The k lines a figure stated to have k lines of symmetry has them along: of the lines through its centre and
    a corner or a side's middle, those a fold on which moves its corners least (a drawing is only roughly exact)."""
    import math
    pts, _ = _pts(f)
    n = len(pts)
    cx, cy = sum(q[0] for q in pts) / n, sum(q[1] for q in pts) / n
    cands = []
    for i in range(n):
        for q in (pts[i], ((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2)):
            if math.hypot(q[0] - cx, q[1] - cy) > 1e-9:
                cands.append(((cx, cy), q))
    def score(line):
        return sum(min(math.hypot(r[0] - q[0], r[1] - q[1]) for q in pts) for r in (_reflect(p, *line) for p in pts))
    out = []
    for line in sorted(cands, key=score):
        ang = math.degrees(math.atan2(line[1][1] - line[0][1], line[1][0] - line[0][0])) % 180
        if all(min(abs(ang - a) % 180, 180 - abs(ang - a) % 180) > 5 for a, _ in out):
            out.append((ang, line))
        if len(out) == k:
            break
    return [[[round(a[0], 1), round(a[1], 1)], [round(b[0], 1), round(b[1], 1)]] for _, (a, b) in out]


def _mirror_pairs(f, line, loose=False):
    """The pairs of sides a fold on the line puts on each other (seen), each [i, j] with i < j; loose: the line is
    stated to be a line of symmetry, so each side is paired with the side its image lands nearest."""
    import math
    S = _all_sides(f)
    if loose:
        d = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
        out = set()
        for i, (p, q) in enumerate(S):
            p2, q2 = _reflect(p, *line), _reflect(q, *line)
            j = min(range(len(S)), key=lambda j: min(d(p2, S[j][0]) + d(q2, S[j][1]), d(p2, S[j][1]) + d(q2, S[j][0])))
            if j != i:
                out.add((min(i, j), max(i, j)))
        return [list(x) for x in sorted(out)]
    xs = [q[0] for sd in S for q in sd]
    ys = [q[1] for sd in S for q in sd]
    tol = 0.03 * math.hypot(max(xs) - min(xs), max(ys) - min(ys))
    near = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1]) <= tol
    out = []
    for i, (p, q) in enumerate(S):
        p2, q2 = _reflect(p, *line), _reflect(q, *line)
        for j, (r, s_) in enumerate(S):
            if j > i and ((near(p2, r) and near(q2, s_)) or (near(p2, s_) and near(q2, r))):
                out.append([i, j])
    return out


def _same_length_pairs(f):
    """Sides of congruent polygons that match the first polygon's sides by length (seen): [first's side, side]."""
    import math
    polys = f["polygons"]
    k0 = f["congruent"][0]
    first, off0 = _sides(polys[k0]), sum(len(p) for p in polys[:k0])
    out = []
    for k in f["congruent"][1:]:
        for j, sd in enumerate(_sides(polys[k])):
            L = _len(sd)
            i = min(range(len(first)), key=lambda i: abs(_len(first[i]) - L))
            if abs(_len(first[i]) - L) <= 0.03 * L:
                out.append([off0 + i, sum(len(p) for p in polys[:k]) + j])
    return out


def _outline_sides(f):
    """The sides of a drawing of several polygons that are on its outline: those no other polygon shares."""
    import math
    S = _all_sides(f)
    near = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1]) <= 1.0
    shared = set()
    for i, (p, q) in enumerate(S):
        for j, (r, s_) in enumerate(S):
            if i != j and ((near(p, r) and near(q, s_)) or (near(p, s_) and near(q, r))):
                shared.add(i)
    return [i for i in range(len(S)) if i not in shared]


def _expr_counts(e):
    """The side lengths an expression for a perimeter names, with how many of each: "(2 × 6 1/2) + 3 1/4" is two
    of 6 1/2 and one of 3 1/4."""
    from fractions import Fraction as Fr
    out = {}
    for term in e.replace("(", "").replace(")", "").split(" + "):
        k, _, x = term.partition(" × ")
        if not x:
            k, x = "1", k
        w, _, f = x.strip().partition(" ")
        v = Fr(w) + (Fr(f) if f else 0) if "/" not in w else Fr(w)
        out[v] = out.get(v, 0) + int(k)
    return out


def _lengths_match(lengths, e):
    from fractions import Fraction as Fr
    if any(x is None for x in lengths):
        return False
    have = {}
    for x in lengths:
        v = Fr(x) if isinstance(x, (int, Fr)) else Fr(x[0], x[1]) if len(x) == 2 else Fr(x[0]) + Fr(x[1], x[2])
        have[v] = have.get(v, 0) + 1
    return have == _expr_counts(e)


# the lines of symmetry of a named kind, as a learner recalls them for the kind in general
_SYM_OF_KIND = {"square": 4, "rectangle": 2, "rhombus": 2, "equilateral_triangle": 3, "isosceles_triangle": 1,
                "circle": "many", "parallelogram": 0}

# what kind every angle of a named kind of shape is
_ANGLE_OF_KIND = {"acute_triangle": "acute", "rectangle": "right", "square": "right"}


def _int(*xs):
    return all(isinstance(x, int) and not isinstance(x, bool) for x in xs)

def _digit(*xs):
    return _int(*xs) and all(0 <= x <= 9 for x in xs)

def _pow10(p):
    return _int(p) and p in (10, 100, 1000, 10000, 100000, 1000000)

def _disjoint(vals):
    seen = set()
    for v in vals:
        for k, c in enumerate(reversed(str(v))):
            if c != "0":
                if k in seen:
                    return False
                seen.add(k)
    return True

def _zeros(n):
    return len(str(n)) - len(str(n).rstrip("0"))

def _split(n):
    return [int(c) for c in reversed(str(n))]

def _dec_read(s):
    """'0.37' -> [37, 100]; '0.4' -> [4, 10]; '1.32' -> [132, 100]: the digits after the whole, counted in the last place's unit."""
    w, _, f = str(s).partition(".")
    return [int((w or "0") + f), 10 ** len(f)]

def _dec_units(s, u):
    x = _F(str(s)) * u
    return int(x) if x.denominator == 1 else None


def _dec_digits(s):
    w, _, f = str(s).partition(".")
    f = f + "0" * (2 - len(f))
    return [int(w or 0), int(f[0]), int(f[1])]

def _div_eq(s):
    m = _re_ports.fullmatch(r"\s*(\w+)\s*÷\s*(\w+)\s*=\s*(\w+)\s*", str(s))
    return m.groups() if m else None


def _blank_cases(open_, c, side):
    hi, lo = (">", "<") if side == "a" else ("<", ">")
    return {"settled": [[d, hi if d > c else lo] for d in open_ if d != c], "open": [d for d in open_ if d == c]}


def _cases_join(v):
    digits, rest = v[0], list(v[1:])
    rel = rest.pop() if rest and rest[-1] in ("<", ">", "=") else "="
    settled = [p for c in rest for p in c["settled"]]
    open_ = rest[-1]["open"] if rest else digits
    return sorted(settled + [[d, rel] for d in open_])


def _amount_val(v):
    """The value of an amount as a value on the page holds it: n, [n, d], [w, n, d], or a decimal "8.13"."""
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, str):
        try:
            return _F(v)
        except ValueError:
            return None
    if isinstance(v, list) and len(v) == 2 and _int(*v) and v[1]:
        return _F(v[0], v[1])
    if isinstance(v, list) and len(v) == 3 and _int(*v) and v[2]:
        return v[0] + _F(v[1], v[2])
    return None


def _plot_mark(plot, x):
    out = [list(e) for e in plot]
    for e in out:
        if _amount_val(e[0]) == _amount_val(x):
            e[1] += 1
            return out
    out.append([x, 1])
    return sorted(out, key=lambda e: _amount_val(e[0]))


def _finest(xs):
    ds = [x[-1] for x in xs if isinstance(x, list)]
    return [1, max(ds)] if ds else 1


def _as_product(s):
    m = _re_ports.fullmatch(r"\s*([\d,]+)\s*([×÷])\s*([\d,]+)\s*=\s*([\d,]+)\s*", str(s))
    if not m:
        return None
    a, op, b, c = int(m[1].replace(",", "")), m[2], int(m[3].replace(",", "")), int(m[4].replace(",", ""))
    return [c, a, b] if op == "×" else [a, b, c]


def _put_value(tree, name, value):
    if tree == name:
        return value
    if isinstance(tree, list) and tree and tree[0] in ("+", "−", "×", "÷"):
        return [tree[0], _put_value(tree[1], name, value), _put_value(tree[2], name, value)]
    if isinstance(tree, list) and len(tree) == 2 and not (isinstance(tree[0], int) and isinstance(tree[1], int)):
        return [_put_value(tree[0], name, value), _put_value(tree[1], name, value)]
    return tree


def _from_eq(s):
    m = _re_ports.fullmatch(r"\s*([\d,]+)\s*=\s*([\d,]+)\s*×\s*([\d,]+)\s*", str(s))
    return [int(x.replace(",", "")) for x in m.groups()] if m else None


def _ruler(x, m):
    k = round(_amount_val(x) / _amount_val(m))
    v = k * _amount_val(m)
    w, f = int(v), v - int(v)
    return int(v) if f == 0 else [f.numerator, f.denominator] if w == 0 else [w, f.numerator, f.denominator]


def _cut(f):
    """The pieces a polygon is cut into by one segment joining two of its corners."""
    poly, segs = f.get("polygon"), f.get("segments", [])
    if not poly or len(segs) != 1:
        return None
    a, b = [list(p) for p in segs[0]]
    if a not in poly or b not in poly:
        return None
    i, j = sorted((poly.index(a), poly.index(b)))
    return [{"polygon": poly[i:j + 1]}, {"polygon": poly[j:] + poly[:i + 1]}]


def _has_part(f, part):
    segs = {frozenset(s) for s in f["segments"]}
    if part[0] == "segment":
        return frozenset(part[1:]) in segs
    a, v, b = part[1:]
    return frozenset((a, v)) in segs and frozenset((v, b)) in segs


def _with_signs(v):
    xs, signs = v[:-1], v[-1]
    tree = xs[0]
    for s, x in zip(signs, xs[1:]):
        tree = [s, tree, x]
    return tree


_DEC_PLACE = ["hundredths", "tenths", "ones", "tens", "hundreds", "thousands"]


def _scale_read(labels, each, level):
    below = max((m for m, _ in labels if m <= level), default=None)
    if below is None:
        return level * each
    return dict(labels)[below] + (level - below) * each


def _dec_pad(s, k):
    w, _, f = str(s).partition(".")
    return w + ("." + f.ljust(k, "0") if k else "")


def _dec_w(n, d):
    if d == 10:
        return f"{n // 10}.{n % 10}"
    return f"{n // 100}.{n % 100:02d}"


# ---- number names
_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def _words999(n):
    out = []
    if n >= 100:
        out.append(_ONES[n // 100] + " hundred")
        n %= 100
    if n >= 20:
        out.append(_TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else ""))
    elif n:
        out.append(_ONES[n])
    return " ".join(out)


def _read999(w):
    """The number 1 to 999 a number name's words (a list, one word each) name, or None."""
    if not (isinstance(w, list) and w and all(isinstance(x, str) for x in w)):
        return None
    w = " ".join(w)
    total, hund = 0, 0
    parts = w.replace("-", " ").split()
    i = 0
    if len(parts) >= 2 and parts[1] == "hundred" and parts[0] in _ONES[1:10]:
        hund = _ONES.index(parts[0]) * 100
        i = 2
    for x in parts[i:]:
        if x in _TENS[2:]:
            total += _TENS.index(x) * 10
        elif x in _ONES:
            total += _ONES.index(x)
        else:
            return None
    n = hund + total
    return n if 1 <= n <= 999 and _words999(n) == w else None

def _periods(w):
    """A number name's words split at "thousand": the words before it and the words after (either may be empty)."""
    if "thousand" not in w:
        return [[], list(w)]
    i = w.index("thousand")
    return [list(w[:i]), list(w[i + 1:])]



# ---- cards (rounding with number cards)
def _fits(cards, prefix, lo, hi):
    left = list(cards)
    for d in prefix:
        if d not in left:
            return False
        left.remove(d)
    return any(lo <= int("".join(map(str, list(prefix) + list(p)))) <= hi for p in itertools.permutations(left))



_REL_WORDS = {"gt": (">",), "above": (">",), "greater": (">",), "lt": ("<",), "below": ("<",), "less": ("<",),
              "at_least": (">", "="), "at_most": ("<", "="), "equal": ("=",)}


def _decision(fn, picks, arity, bounds=None):
    d = dict(role="choose", arity=arity, run=fn, picks=picks)
    if bounds:
        d["in_bounds"] = bounds
    return d

def _scale(v):
    if v[0] == v[1]:
        return "already the same"
    return "scale one fraction" if (v[1] % v[0] == 0 or v[0] % v[1] == 0) else "use the product of the denominators"

def _ranks(v):
    order = sorted(set(v))
    return [order.index(x) for x in v]

_HALF = {"<": -1, "=": 0, ">": 1}

def _half_settles(an, ad, cn, cd):
    """One half settles the comparison, and each numerator can be doubled as a fact (mul.double's bound: a
    fact's operand is a digit, as mul.fact's are). Past that the benchmark route is not offered: the common
    denominator, which always works, compares them (LOG item 82)."""
    if not PRODUCTIONS["mul.double"]["in_bounds"]([an]) or not PRODUCTIONS["mul.double"]["in_bounds"]([cn]):
        return False
    a, c = _rel(2 * an, ad), _rel(2 * cn, cd)
    return a != c or a == "="

def _num_scale(v):
    if v[0] == v[1]:
        return "already the same"
    return "scale one fraction" if (v[1] % v[0] == 0 or v[0] % v[1] == 0) else "use the product of the numerators"

def _one_settles(an, ad, cn, cd):
    """Placing each fraction against 1 (a benchmark such as 1/2; 1 is the other benchmark the bank
    uses) settles the order when they fall on different sides of 1, or both are 1 (review 12 S-1)."""
    a, c = _rel(an, ad), _rel(cn, cd)
    return a != c or a == "="

def _gap_applies(an, ad, cn, cd):
    """Comparing what each fraction is short of a whole settles it in one comparison when both are below 1,
    short by the same number of parts, of different sizes (review 12 S-1)."""
    return 1 <= an < ad and 1 <= cn < cd and ad - an == cd - cn and ad != cd

def _card_left(v):
    """card.put's cards not yet placed: the whole numbers after the card, before the decisions."""
    out = []
    for x in v[1:]:
        if not _int(x):
            break
        out.append(x)
    return out


def _order_value(x):
    """An ordered item's value, for checking a comparison: a whole number, a decimal or fraction
    written as text ("0.5", "3/4"), or [n, d] / [w, n, d]. None for anything else."""
    from fractions import Fraction
    try:
        if _int(x):
            return Fraction(x)
        if isinstance(x, str):
            return Fraction(x)
        if isinstance(x, (list, tuple)) and len(x) in (2, 3) and all(_int(y) for y in x) and x[-1] > 0:
            return (x[0] if len(x) == 3 else 0) + Fraction(x[-2], x[-1])
    except (ValueError, ZeroDivisionError):
        return None
    return None


def _place_gap(v):
    """(gap, row length) for ord.place's inputs, or None when they do not place the item: the comparisons
    run from the row's greatest down, each "<" but the last; the last is ">" (it goes just after that
    one) or "<" with every member compared (it goes first). Where the item and the row are whole
    numbers, each comparison must be the true one."""
    if not v:
        return None
    rels = []
    for x in reversed(v[1:]):
        if x in ("<", ">"):
            rels.append(x)
        else:
            break
    rels.reverse()
    row = v[1:len(v) - len(rels)]
    if not rels or not row or len(rels) > len(row) or any(x != "<" for x in rels[:-1]):
        return None
    if rels[-1] == "<" and len(rels) != len(row):
        return None
    vals = [_order_value(x) for x in (v[0], *row)]
    if all(x is not None for x in vals):
        if any(_rel(vals[0], vals[-1 - j]) != r for j, r in enumerate(rels)):
            return None
    k = sum(1 for r in rels if r == "<")
    return len(row) - k, len(row)


def _numerators_apply(an, ad, cn, cd):
    """Comparing by the sizes of the parts applies whenever both numerators are at least 1 (creating
    common numerators: equal already, one scaled, or both scaled by the other's numerator;
    review 13 S-1), unless the fractions are the same."""
    if not (an >= 1 and cn >= 1 and ad != cd):   # parts already the same size: scaling numerators shortens nothing (review 14 M-2)
        return False
    # one numerator a multiple of the other: the scale is found by dividing by the smaller, so it must be a
    # divisor some division step takes (a division fact's divisor, or 10 for pv.div10); past that the common
    # denominator compares them (LOG item 83). Neither a multiple: both are scaled by multiplying, which has no
    # such limit.
    if an != cn and (an % cn == 0 or cn % an == 0):
        lo, hi = min(an, cn), max(an, cn)
        return PRODUCTIONS["div.fact"]["in_bounds"]([hi, lo]) or lo == 10
    return True

# the sides fac.pick_side tries: any whole number from 2 to 9
_SIDE = (2, 9)

def _shape(x):
    """A drawn shape cut into equal parts, some shaded: displayed as a picture, so its counts are not on the
    page as numbers (tools/catalog.py `draw`)."""
    return isinstance(x, dict) and _int(x.get("parts"), x.get("shaded"))


def _rel(a, b):
    return "<" if a < b else ">" if a > b else "="

def _add_fact(a, b):
    """An addition fact: two digits (a larger number and a digit is `add.digit_on`, P.canonical)."""
    return _int(a, b) and 0 <= a <= 9 and 0 <= b <= 9


# ---- relations a source told as a story. A source's story is presentation (P "A source's story is presentation"),
# so a problem stores the things it describes: a list of parts, each the relations one clause states ("asks"),
# each with its situation and its quantities `q` (in the order the inverse operation takes them: whole first,
# then the part or the divisor). A quantity the problem does not state, found by an earlier step, is an empty
# place ({"found": True}, `_blank`) that the step reading the relation fills from what it takes in.
# Each situation is its own recognition (§7.15 items 9 and 10; LOG item 45): what the clause describes
# and which of its quantities is sought. Its pattern says which relation the known quantities fill:
# a product of known factors, a sum of known parts, a factor of a known product, or a part of a known whole.
PATTERN = {"equal_groups_total": "product", "area": "product", "join": "sum", "perimeter": "sum",
           "take_away": "part", "missing_part": "part", "share_equally": "factor", "how_many_groups": "factor",
           "area_side": "factor", "square_side": "factor", "square_area": "square",
           # an equation with an unknown addend, read as a missing part (review 9 M-5); a square's perimeter, 4 × side
           "equation_addend": "part", "square_perimeter": "product", "add_to_make": "part",
           # "k times as many as a": a comparison of two quantities, not groups (one quantity is a multiple of the
           # other), so its own recognition, though it finds its unknown by the same operation (LOG item 45)
           "times_as_many": "product"}
INVERSE = {"sum": "+", "part": "−", "product": "×", "factor": "÷", "square": "√"}

def _missing_mul(k, total):
    """`k × ? = total` is a recalled fact (the bounds of div.fact), other than × 1 or a number by itself, which
    are their own keys with no second method (`div.one`, `div.self`; LOG items 42, 74, 75)."""
    return _int(k, total) and 2 <= k <= 10 and k != total and 0 <= total <= 10 * k and total % k == 0

def _missing_add(k, total):
    """`k + ? = total` is a recalled fact, other than + 0 or a number from itself, which are their own keys
    with no second method (as `_missing_mul`; LOG item 78)."""
    return _int(k, total) and 1 <= k < total and _add_fact(k, total - k)

def _part(x):
    return isinstance(x, dict) and isinstance(x.get("asks"), list)

def _matches(ask, sit, r, found=()):
    """The relation as the recognition writes it: the operation that finds its unknown (INVERSE of its
    pattern), then its known quantities: a product's factors and a sum's parts in any order; a factor's
    product then the known factor; a part's whole then the known parts. The operation is what the reading
    adds; the quantities alone would be the clause's numbers copied out."""
    if ask["situation"] != sit or not isinstance(r, list) or not r:
        return False
    pat = PATTERN[sit]
    if r[0] != INVERSE[pat]:
        return False
    return _qfit(ask["q"], r[1:], found, pat in ("product", "sum"))


def _blank(x):
    """A quantity a relation holds that the problem does not state: one found by an earlier step (another
    relation's result, a rounded number, a fact such as a straight angle's 180). It is shown as an empty place,
    never as its value, which would give the earlier step away (P "A source's story is presentation")."""
    return isinstance(x, dict) and x.get("found") is True


def _found(v):
    """The quantities a step's inputs after the first bring in, a list's items included: what fills a relation's
    empty places."""
    out = []
    for x in v[1:]:
        if _part(x):
            continue
        out.extend(x if isinstance(x, list) else [x])
    return out


def _qfit(q, r, found, any_order):
    """Does r put the relation's quantities in place: each stated one as stated, and each empty place filled by one
    of the quantities found (any order for a sum's parts and a product's factors)?"""
    if not isinstance(r, list) or len(r) != len(q):
        return False
    if not any_order:
        return all((ri in found) if _blank(qi) else ri == qi for qi, ri in zip(q, r))
    rest = list(r)
    for qi in q:
        if not _blank(qi):
            if qi not in rest:
                return False
            rest.remove(qi)
    return all(x in found for x in rest)


def _fills(q, found):
    """Each way to fill the relation's empty places with the quantities found, in order."""
    k = sum(1 for x in q if _blank(x))
    for pick in itertools.permutations(found, k):
        it = iter(pick)
        yield [next(it) if _blank(x) else x for x in q]

def _relation(sit):
    """Reading a clause as a relation with one quantity unknown, and putting its known quantities in their
    places (note 43 Q1: which quantities go where is part of the step). Inputs: the clause, the earlier
    clauses it reads with, and any earlier result it refers to (one of the quantities placed, or all)."""
    def check(v, r):
        return any(_matches(a, sit, r, _found(v)) for a in v[0]["asks"]) and all(_part(x) or x in r[1:] or x == r[1:] for x in v[1:])

    def options(v):
        # every result the check accepts: the operation, then the clause's known quantities in each order it takes
        pat = PATTERN[sit]
        out = [[INVERSE[pat], *o] for a in v[0]["asks"] if a["situation"] == sit for f in _fills(a["q"], _found(v))
               for o in (itertools.permutations(f) if pat in ("product", "sum") else [f])]
        return [r for r in out if check(v, r)]
    return dict(role="recognize", arity=None, in_bounds=lambda v: len(v) >= 1 and _part(v[0]), check=check, options=options)

# A relation read from quantities already found, not from a clause (a part of a full turn, a tick's worth,
# units converted; review 13 S-2). Its premises are two numbers and what they count, not a clause, so it is
# a step type of its own (P §7.3 "Ingredients": one schema, one type), and the clause-reading rel.* is not
# held by a learner who holds it, nor the reverse. Three schemas, by where the unknown sits: so many of a
# size (the total unknown), a whole cut into so many equal parts (the size unknown), a whole in parts of a
# size (the count unknown). The result is the operation that finds the unknown, then the two quantities in
# the order it takes them; which schema is read is the step.
QTY_RELATION = {"rel.equal_groups_total": "qty.groups_total", "rel.square_perimeter": "qty.groups_total",
                "rel.share_equally": "qty.share", "rel.how_many_groups": "qty.how_many",
                "geo.rect_sides": "geo.rect_sides_from"}
# Every in-scope problem of grade 4's domain is traced (note 156 §4, the domain screen), so the uses in the bank
# are all the uses there are and procedure/dag.py reads edges off them.
DOMAIN_TRACED = True

# names a solution's text writes for a move another name covers whatever the values (P §7.3): one type
RENAMED = {"pv.tens": "pv.tens_count", "sub.lend": "cnt.prev"}


def canonical(rule, v):
    """The one step type for a step whose typed premises another name also covers (P §7.9 rule 3: a key is
    the role, the typed conclusion and the typed premises; equal keys are one type, different keys never
    united). Only two things in a key are read off the values here, because a bare number carries no other
    sort: (1) a law's special premise: a number times 1 is `mul.one`, by 1 `div.one`, shared into itself
    `div.self`, less itself `sub.self`, 0s added or taken `pv.bring_down` / `pv.all_zero`, and a share that
    fits exactly is the fact `div.fact` (`div.qdigit` is the largest that fits, with some left); (2) whether
    an addend is one digit: a digit and a digit is the fact `add.fact`, a larger number and a digit
    `add.digit_on`, numbers whose places differ `pv.combine`. Two names for one schema take the one name:
    the tens in a number, carried or not, are `pv.tens_count`; one taken from a place, lent or not, is
    `cnt.prev` (what lending adds is where the one goes, a separate step); one more, in a place or in a count,
    is `cnt.next`. Every other name is the move the
    solution writer made, never re-typed by a bound. A relation read from two quantities rather than a
    clause is QTY_RELATION's."""
    if rule in QTY_RELATION and v and not _part(v[0]):
        return QTY_RELATION[rule]
    rule = RENAMED.get(rule, rule)
    if rule == "add.fact" and _int(*v) and max(v) >= 10 and min(v) >= 1:
        rule = "add.digit_on"
    if rule == "add.digit_on" and _int(*v) and _disjoint(v):
        return "pv.combine"
    if rule == "div.qdigit" and _int(*v) and 1 <= v[1] <= 9 and v[0] % v[1] == 0:
        rule = "div.fact"
    if rule == "pv.div10" and len(v) == 1:
        rule = "pv.tens_count"  # with no 10 shown, a number ÷ 10 is how many tens it has (thirteenth review)
    if rule in ("pv.place_ratio", "pv.div10") and len(v) == 2 and _int(*v) and _pow10(v[0]) and _pow10(v[1]) and v[0] > v[1]:
        return "pv.units_in"    # a power of ten in a smaller one: the overlap is the narrower type's
    if rule == "mul.fact" and _int(*v) and 0 in v[:2]:
        return "mul.zero"       # a law's special premise, as × 1 is (thirteenth review)
    if rule == "div.fact" and _int(*v) and v[0] == 0 and v[1] >= 1:
        return "div.zero"
    if rule == "mul.fact" and _int(*v) and 1 in v[:2]:
        return "mul.one"        # either factor 1 (twelfth review: 1 × 5 was a fact, 5 × 1 not)
    if rule == "div.fact" and _int(*v) and v[1] == 1:
        return "div.one"
    if rule == "div.fact" and _int(*v) and v[0] == v[1] >= 1:
        return "div.self"
    if rule == "sub.fact" and _int(*v) and v[0] == v[1] >= 1:
        return "sub.self"
    if rule in ("add.fact", "sub.fact") and _int(*v) and v[1] == 0 or rule == "add.fact" and _int(*v) and v[0] == 0:
        return "pv.all_zero" if v[0] == v[1] == 0 else "pv.bring_down"
    return rule

PATTERN_OF_QTY = {"qty.groups_total": "product", "qty.share": "factor", "qty.how_many": "factor"}

def _rect_sides(v, r):
    """A rectangle's four sides from its length and width: two of each (opposite sides are equal). Read from
    a clause, or from a length and width already found (review 12 M-3)."""
    if not (isinstance(r, list) and len(r) == 4 and r[0] == r[2] and r[1] == r[3]):
        return False
    return any(PATTERN[a["situation"]] == "sum" and _qfit(a["q"], r, _found(v), True) for a in v[0]["asks"]) and all(_part(x) or x in r for x in v[1:])

def _same_count(v):
    a, b = v[0]["asks"], v[1]["asks"]
    return (len(a) == len(b) == 1 and a[0]["situation"] == b[0]["situation"] == "equal_groups_total"
            and a[0]["q"][0] == b[0]["q"][0] and any(x["situation"] == "join" for x in v[2]["asks"]))

def _leftover_kind(part):
    return next((a["leftover"] for a in part["asks"] if "leftover" in a), None) if _part(part) else None


PRODUCTIONS = {
    # ---- base: what every player the course is for can already do
    "copy": dict(role="execute", arity=1, run=lambda v: v[0], gesture="drag a value to a place",
                 base="moving a value, unchanged, to another place; which value and where are separate steps"),
    "ans.state": dict(role="execute", arity=None, run=lambda v: v[0] if len(v) == 1 else list(v),
                      gesture="write the answer's parts in the answer boxes",
                      base="putting an answer already reached into the answer boxes",
                      ends="what it writes is the answer, the end state; no step reads the answer boxes"),

    # ---- place value
    "pv.split": dict(role="execute", arity=1, run=lambda v: _split(v[0]),
                     in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_999),
    # digits written side by side, the highest place first, read as one number (a count of the lowest place's
    # unit: 3 hundreds left and 6 tens are 36 tens); a 0 in front reads as nothing
    "pv.compose": dict(role="execute", arity=None, run=lambda v: int("".join(str(d) for d in v)),
                       in_bounds=lambda v: 1 <= len(v) <= 7 and _int(v[0]) and 0 <= v[0] <= 9_999 and _digit(*v[1:])),
    # a digit, or a count of one place's units, written as a number from its place (inputs: the count and the
    # place, counted from the ones, read off the chart's column or found by a step): one schema whatever the
    # place (P §7.3; LOG item 70). 36 tens is 360.
    "pv.term": dict(role="execute", arity=2, run=lambda v: v[0] * 10 ** v[1],
                    in_bounds=lambda v: _int(*v) and 0 <= v[0] <= 999 and 1 <= v[1] <= 6),
    # a count of thousands read from a number name ("four thousand"): the word, not a column, names the place
    "name.thousand": dict(role="execute", arity=1, run=lambda v: v[0] * 1000, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 999),
    "pv.decide_term": _decision(lambda v: "write a term" if v[0] else "no term", "write a term", 1, lambda v: _digit(v[0])),
    "pv.decide_no_term": _decision(lambda v: "write a term" if v[0] else "no term", "no term", 1, lambda v: _digit(v[0])),
    "pv.zero_out": dict(role="execute", arity=1, run=lambda v: 0, in_bounds=lambda v: _digit(v[0])),
    # a count of tenths or hundredths as wholes and what is left (inputs: the count, 10 or 100): the digits above the
    # tens (or hundreds) place are the wholes
    "pv.wholes_and_rest": dict(role="execute", arity=2, run=lambda v: [v[0] // v[1], v[0] % v[1]],
                               in_bounds=lambda v: _int(*v) and _pow10(v[1]) and 0 <= v[0] <= 9_999_999),
    # wholes and a fraction written as one mixed number (inputs: the wholes, the fraction)
    "mix.write": dict(role="execute", arity=2, run=lambda v: [v[0], v[1][0], v[1][1]],
                      in_bounds=lambda v: _int(v[0]) and v[0] >= 1 and isinstance(v[1], list) and len(v[1]) == 2 and 0 < v[1][0] < v[1][1]),
    # which of several is greatest (or least), from the comparisons that found it (inputs: the one kept, then the
    # comparisons): it is the one kept
    "sel.extreme": dict(role="infer", arity=None, run=lambda v: v[0], in_bounds=lambda v: len(v) >= 2),
    # the relation read the other way round (input: a relation): a > b is b < a
    "rel.flip": dict(role="infer", arity=1, run=lambda v: {"<": ">", ">": "<", "=": "="}[v[0]], in_bounds=lambda v: v[0] in ("<", ">", "=")),
    # whether a relation is the one a clue or range asks for (inputs: the relation found, the word naming what is
    # asked: greater, less, at least, at most)
    "test.rel_matches": dict(role="infer", arity=2, run=lambda v: v[0] in _REL_WORDS[v[1]],
                             in_bounds=lambda v: v[0] in ("<", ">", "=") and v[1] in _REL_WORDS),
    # whether a relation found is equality (input: the relation)
    "test.rel_equal": dict(role="infer", arity=1, run=lambda v: v[0] == "=", in_bounds=lambda v: v[0] in ("<", ">", "=")),
    # a scale chosen to make an equal fraction: any whole number above 1 works (input: the fraction's denominator);
    # the result is the scale picked, 2, 3, ... in turn
    "frac.pick_scale": dict(role="execute", arity=2, run=lambda v: v[1] + 1, in_bounds=lambda v: _int(*v) and v[0] >= 1 and 1 <= v[1] <= 20),
    # no fraction with this denominator equals it: the scale does not divide the numerator (input: that test)
    "frac.none_with_denominator": dict(role="infer", arity=1, run=lambda v: "none", in_bounds=lambda v: v[0] is False),
    # n/d is n copies of 1/d (inputs: the numerator and the denominator)
    "frac.as_unit_times": dict(role="infer", arity=2, run=lambda v: [v[0], [1, v[1]]], in_bounds=lambda v: _int(*v) and v[0] >= 1 and v[1] >= 2),
    # the multiple of a unit just below a number smaller than the unit (inputs: the number, the unit): 0
    "rnd.below_unit": dict(role="infer", arity=2, run=lambda v: 0, in_bounds=lambda v: _int(*v) and 0 <= v[0] < v[1]),
    # the digit of a number in the place just below a rounding place (inputs: the number, the place); a place above
    # the number's first digit holds 0
    "pv.next_digit": dict(role="recognize", arity=2, run=lambda v: v[0] // 10 ** (v[1] - 1) % 10,
                          in_bounds=lambda v: _int(*v) and v[0] >= 0 and v[1] >= 1),
    # the place a unit names, counted from the ones (1,000 names the thousands, place 3): where rounding to that
    # unit applies, which places become 0 and which stay (P §7.15 item 6: choosing where to apply is a step)
    "pv.place_of_unit": dict(role="recognize", arity=1, run=lambda v: _zeros(v[0]), in_bounds=lambda v: _pow10(v[0]) and v[0] >= 10),
    # how a numerator over 10 is written over 100 (inputs: the numerator and the two denominators): find the
    # scale and multiply, or each tenth is ten hundredths (review 16 M-3)
    "frac.meth_find_scale": dict(role="choose", arity=3, picks="find the scale", in_bounds=lambda v: _int(*v),
                                 check=lambda v, r: r == "find the scale"),
    "frac.meth_tenths": dict(role="choose", arity=3, picks="each tenth is ten hundredths", in_bounds=lambda v: _int(*v),
                             check=lambda v, r: r == "each tenth is ten hundredths" and v[1] == 10 and v[2] == 100),
    # each tenth is ten hundredths: a count of tenths as hundredths (LOG item 78)
    "pv.tenths_as_hundredths": dict(role="execute", arity=1, run=lambda v: v[0] * 10, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 99_999),
    # dividing by ten (inputs: the number, and the 10 it is divided by where that is a value shown; review 11 L-1)
    "pv.div10": dict(role="execute", arity=None, run=lambda v: v[0] // 10, in_bounds=lambda v: len(v) in (1, 2) and _int(v[0]) and 0 <= v[0] <= 9_999_999 and v[0] % 10 == 0 and (len(v) == 1 or v[1] == 10)),
    # how many tens a number has (all its digits above the ones): 46 has 4 tens
    "pv.tens_count": dict(role="execute", arity=1, run=lambda v: v[0] // 10, in_bounds=lambda v: _int(v[0]) and 10 <= v[0] <= 9_999_999),
    "pv.times_pow10": dict(role="execute", arity=2, run=lambda v: v[0] * v[1],
                           in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999 and _pow10(v[1])),
    # the place a product of two places lands in: tens × tens make hundreds (inputs: the two place values, e.g. 20 and 30)
    "pv.unit_product": dict(role="infer", arity=2, run=lambda v: 10 ** (_zeros(v[0]) + _zeros(v[1])),
                            in_bounds=lambda v: _int(*v) and all(x >= 10 and len(str(x).rstrip("0")) == 1 for x in v)),
    # numbers whose nonzero digits are in different places, added by writing each digit in its place
    "pv.combine": dict(role="execute", arity=None, run=lambda v: sum(v),
                       in_bounds=lambda v: len(v) >= 2 and _int(*v) and all(x >= 0 for x in v) and sum(v) <= 9_999_999 and _disjoint(v)),
    # a column whose digits are all 0, with nothing carried in: 0 (inputs: its digits)
    # a digit with only 0s with it in its column is written unchanged (inputs: the digit, then the 0s)
    # a number with only 0s added to it or taken from it is itself (a digit in a column, or any number)
    "pv.bring_down": dict(role="infer", arity=None, run=lambda v: sum(v), in_bounds=lambda v: len(v) >= 2 and _int(*v) and sum(1 for x in v if x != 0) == 1),
    "pv.all_zero": dict(role="infer", arity=None, run=lambda v: 0, in_bounds=lambda v: len(v) >= 2 and all(x == 0 for x in v)),
    "pv.half_unit": dict(role="execute", arity=1, run=lambda v: v[0] // 2, in_bounds=lambda v: _pow10(v[0])),
    "pv.units_in": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                        in_bounds=lambda v: _pow10(v[0]) and _pow10(v[1]) and v[0] > v[1]),
    # a number ending in zeros counted in the unit of a place: 6,000 is 6 thousands, 2,500 is 25 hundreds
    # (inputs: the number and the place, counted from the ones)
    "pv.count_units": dict(role="execute", arity=2, run=lambda v: v[0] // 10 ** v[1],
                           in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 6 and 0 < v[0] <= 9_999_999 and v[0] % 10 ** v[1] == 0),
    "pv.place_ratio": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                           in_bounds=lambda v: _int(*v) and v[1] > 0 and v[0] % v[1] == 0 and _pow10(v[0] // v[1])
                           and str(v[0]).rstrip("0") == str(v[1]).rstrip("0")),
    "pv.place_of": dict(role="recognize", arity=2, run=lambda v: v[0].index(v[1]) if v[1] in v[0] else None,
                        in_bounds=lambda v: isinstance(v[0], list) and _digit(v[1]) and v[0].count(v[1]) == 1),
    # the value of a digit in place k (inputs: the digit, its place found by pv.place_of)
    "pv.count_places": dict(role="recognize", arity=1, run=lambda v: len(v[0]), in_bounds=lambda v: isinstance(v[0], list) and 1 <= len(v[0]) <= 7),
    "pv.ones": dict(role="execute", arity=1, run=lambda v: v[0] % 10, in_bounds=lambda v: _int(v[0]) and 10 <= v[0] <= 99),
    "pv.add_ten": dict(role="execute", arity=1, run=lambda v: v[0] + 10, in_bounds=lambda v: _digit(v[0])),

    # ---- comparing
    "cmp.digits": dict(role="infer", arity=2, run=lambda v: _rel(*v), in_bounds=lambda v: _digit(*v)),
    "cmp.decide_next_place": _decision(lambda v: "compare the next place" if v[0] == "=" else "settled", "compare the next place", 1,
                                       lambda v: v[0] in ("<", ">", "=")),
    "cmp.decide_settled": _decision(lambda v: "compare the next place" if v[0] == "=" else "settled", "settled", 1,
                                    lambda v: v[0] in ("<", ">", "=")),
    # lining up (inputs: place counts, or the digits of one place): the rank of each, ties sharing one
    # a number written in its spot in the order (inputs: the number, then the comparisons or orderings that put it there)
    # inputs: the item, then its comparisons with the placed items from the greatest down; it goes just after
    # the first one it is greater than, or first when it is less than all, so every comparison before the last
    # is "<" (review 22 M-2)
    # inserting: the gap the item goes in, counted from the start of the row (inputs: the item, the row
    # placed so far from least to greatest, then the comparisons with the row from its greatest down)
    "ord.place": dict(role="execute", arity=None, run=lambda v: _place_gap(v)[0],
                      in_bounds=lambda v: _place_gap(v) is not None),
    # lining up: the number that comes next, read off the rankings (inputs: the number, then the rankings
    # that put it there; LOG item 80)
    # inputs: the number taken, the numbers not yet taken, then the rankings that order them; the number
    # taken is less than every other one left (review 22 M-2)
    "ord.next": dict(role="infer", arity=None, run=lambda v: v[0],
                     in_bounds=lambda v: len(v) >= 3 and _int(v[0]) and any(_int(x) for x in v[1:])
                     and all(v[0] < x for x in v[1:] if _int(x))),
    "ord.by_places": dict(role="infer", arity=None, run=lambda v: _ranks(v), in_bounds=lambda v: len(v) >= 2 and all(_int(x) and 1 <= x <= 7 for x in v)),
    "ord.by_digit": dict(role="infer", arity=None, run=lambda v: _ranks(v), in_bounds=lambda v: len(v) >= 2 and _digit(*v)),
    "ord.decide_settled": _decision(lambda v: "settled" if len(set(v[0])) == len(v[0]) else "compare the next place", "settled", 1, lambda v: isinstance(v[0], list)),
    "ord.decide_next_place": _decision(lambda v: "settled" if len(set(v[0])) == len(v[0]) else "compare the next place", "compare the next place", 1, lambda v: isinstance(v[0], list)),
    # comparing whole numbers: first by how many places (input: the relation of the place counts)
    "cmp.decide_more_places": _decision(lambda v: "line up the places" if v[0] == "=" else "more places wins", "more places wins", 1, lambda v: v[0] in ("<", ">", "=")),
    "cmp.decide_same_places": _decision(lambda v: "line up the places" if v[0] == "=" else "more places wins", "line up the places", 1, lambda v: v[0] in ("<", ">", "=")),
    # comparing mixed numbers: first the wholes (input: their relation)
    "mix.decide_wholes_differ": _decision(lambda v: "compare the fractions" if v[0] == "=" else "the wholes settle it", "the wholes settle it", 1, lambda v: v[0] in ("<", ">", "=")),
    "mix.decide_wholes_equal": _decision(lambda v: "compare the fractions" if v[0] == "=" else "the wholes settle it", "compare the fractions", 1, lambda v: v[0] in ("<", ">", "=")),
    # keeping the best so far (closest, …): the relation of the new candidate's measure to the best's
    "cmp.decide_take": _decision(lambda v: "take the new one" if v[0] == "<" else "keep the one you have", "take the new one", 1, lambda v: v[0] in ("<", ">", "=")),
    "cmp.decide_keep": _decision(lambda v: "take the new one" if v[0] == "<" else "keep the one you have", "keep the one you have", 1, lambda v: v[0] in ("<", ">", "=")),
    # inserting into an ordered list: the relation of the new item to the one compared
    "ins.decide_here": _decision(lambda v: "place it here" if v[0] == ">" else "go lower", "place it here", 1, lambda v: v[0] in ("<", ">")),
    "ins.decide_lower": _decision(lambda v: "place it here" if v[0] == ">" else "go lower", "go lower", 1, lambda v: v[0] in ("<", ">")),
    # the distance between two numbers: which to take from which (input: the candidate's relation to the number)
    "dist.decide_from_candidate": _decision(lambda v: "take the number from it" if v[0] == ">" else "take it from the number", "take the number from it", 1, lambda v: v[0] in ("<", "=", ">")),
    "dist.decide_from_number": _decision(lambda v: "take the number from it" if v[0] == ">" else "take it from the number", "take it from the number", 1, lambda v: v[0] in ("<", "=", ">")),   # a candidate equal to the number is not above it: 0 away (LOG item 83)
    # two fractions with the same denominator: compare the numerators (inputs: n1, d1, n2, d2)
    # two counts of same-size parts compared (inputs: how the counts compare, and the two denominators that make
    # the parts the same size): the fractions compare as their counts do. The counts are compared as whole
    # numbers first, a step of their own (`cmp.digits` or comparing by places)
    "frac.cmp_like": dict(role="infer", arity=3, run=lambda v: v[0], in_bounds=lambda v: v[0] in ("<", "=", ">") and _int(v[1], v[2]) and v[1] == v[2] >= 1),
    "test.relation": dict(role="infer", arity=2, run=lambda v: v[0] == v[1], in_bounds=lambda v: all(x in ("<", ">", "=") for x in v)),
    "test.equal": dict(role="infer", arity=2, run=lambda v: v[0] == v[1], in_bounds=lambda v: _int(*v) or all(isinstance(x, list) for x in v)),
    "test.zero": dict(role="infer", arity=1, run=lambda v: v[0] == 0, in_bounds=lambda v: _int(v[0])),
    "logic.and": dict(role="infer", arity=2, run=lambda v: bool(v[0] and v[1]), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),
    "logic.and_not": dict(role="infer", arity=2, run=lambda v: bool(v[0] and not v[1]), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),

    # ---- facts (recalled in one step)
    # a digit added on to a sum past the facts, inside a column or a short list (25 + 7)
    "add.digit_on": dict(role="execute", arity=2, run=lambda v: v[0] + v[1], in_bounds=lambda v: _int(*v) and 10 <= v[0] <= 99 and 1 <= v[1] <= 9 and v[0] + v[1] <= 99),
    "add.fact": dict(role="execute", arity=2, run=lambda v: v[0] + v[1], in_bounds=lambda v: _add_fact(*v) and min(v) >= 1),
    # a subtraction fact is an addition fact read backwards: a − b where b + (a − b) is an addition fact
    "sub.fact": dict(role="execute", arity=2, run=lambda v: v[0] - v[1], in_bounds=lambda v: _int(*v) and 1 <= v[1] < v[0] and _add_fact(v[1], v[0] - v[1])),
    # a number take away itself leaves nothing
    "sub.self": dict(role="infer", arity=2, run=lambda v: 0, in_bounds=lambda v: _int(*v) and v[0] == v[1] and v[0] >= 1),
    # 1 group of a number is the number (inputs: the number, 1)
    "div.one": dict(role="infer", arity=2, run=lambda v: v[0], in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_999 and v[1] == 1),
    "div.self": dict(role="infer", arity=2, run=lambda v: 1, in_bounds=lambda v: _int(*v) and v[0] == v[1] and v[0] >= 1),
    "mul.one": dict(role="infer", arity=2, run=lambda v: v[0] * v[1], in_bounds=lambda v: _int(*v) and 1 in v and 0 <= v[0] * v[1] <= 9_999_999),
    # whether a place of a factor takes part in the partial products
    "mul.fact": dict(role="execute", arity=2, run=lambda v: v[0] * v[1], in_bounds=lambda v: _digit(*v) and 1 not in v and 0 not in v),
    # any number times 0, or 0 times a number, is 0
    "mul.zero": dict(role="infer", arity=2, run=lambda v: 0, in_bounds=lambda v: _int(*v) and 0 in v and max(v) <= 9_999_999),
    # 0 shared into any number of groups leaves 0 in each
    "div.zero": dict(role="infer", arity=2, run=lambda v: 0, in_bounds=lambda v: _int(*v) and v[0] == 0 and v[1] >= 1),
    "div.fact": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                     in_bounds=lambda v: _int(*v) and 2 <= v[1] <= 9 and 1 <= v[0] <= 9 * v[1] and v[0] % v[1] == 0 and v[0] != v[1]),
    "div.qdigit": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                       in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 9 and 0 <= v[0] < 10 * v[1] and v[0] % v[1] != 0),
    # the digit of a quotient by a two-digit divisor: the most groups of it that fit, found by its multiples
    "div.qdigit_2": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                         in_bounds=lambda v: _int(*v) and 10 <= v[1] <= 9_999 and 0 <= v[0] < 10 * v[1]),
    # divisibility by the ones digit: input the ones digit
    "test.even": dict(role="infer", arity=1, run=lambda v: v[0] % 2 == 0, in_bounds=lambda v: _digit(v[0])),
    "test.ends_0_or_5": dict(role="infer", arity=1, run=lambda v: v[0] in (0, 5), in_bounds=lambda v: _digit(v[0])),
    "test.ends_0": dict(role="infer", arity=1, run=lambda v: v[0] == 0, in_bounds=lambda v: _digit(v[0])),
    "test.divides": dict(role="infer", arity=2, run=lambda v: v[0] % v[1] == 0,
                         in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 9 and 0 <= v[0] <= 9 * v[1]),   # n among k's multiplication facts (digits, as mul.fact)
    "mul.double": dict(role="execute", arity=1, run=lambda v: 2 * v[0], in_bounds=lambda v: _digit(v[0])),

    # ---- counting on and back by one
    "cnt.next": dict(role="execute", arity=1, run=lambda v: v[0] + 1, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_998),
    "cnt.prev": dict(role="execute", arity=1, run=lambda v: v[0] - 1, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 9_999_999),

    # ---- column algorithms: carrying, regrouping, place by place
    "add.decide_carry": _decision(lambda v: "carry" if v[0] >= 10 else "no carry", "carry", 1, lambda v: _int(v[0]) and 0 <= v[0] <= 99),
    "add.decide_no_carry": _decision(lambda v: "carry" if v[0] >= 10 else "no carry", "no carry", 1, lambda v: _int(v[0]) and 0 <= v[0] <= 99),
    # carrying: a column's sum of 10 or more, its ones kept in the column and its tens carried to the next
    "add.carry": dict(role="execute", arity=1, run=lambda v: [v[0] % 10, v[0] // 10], in_bounds=lambda v: _int(v[0]) and 10 <= v[0] <= 99),
    "sub.decide_regroup": _decision(lambda v: "regroup" if v[0] < v[1] else "no regroup", "regroup", 2, lambda v: _digit(*v)),
    "sub.decide_no_regroup": _decision(lambda v: "regroup" if v[0] < v[1] else "no regroup", "no regroup", 2, lambda v: _digit(*v)),
    "sub.decide_look_further": _decision(lambda v: "look further left" if v[0] == 0 else "take one here", "look further left", 1, lambda v: _digit(v[0])),
    "sub.decide_lend_here": _decision(lambda v: "look further left" if v[0] == 0 else "take one here", "take one here", 1, lambda v: _digit(v[0])),
    "div.decide_divide": _decision(lambda v: "zero in this place" if v[0] < v[1] else "divide", "divide", 2, lambda v: _int(*v) and 1 <= v[1] <= 9_999),
    "div.decide_zero": _decision(lambda v: "zero in this place" if v[0] < v[1] else "divide", "zero in this place", 2, lambda v: _int(*v) and 1 <= v[1] <= 9),

    # ---- rounding
    # rounding by the halfway number between the two multiples (review 13 M-4): the method choice, then up or down by the number against the halfway number (input: that relation)
    "rnd.meth_digit": dict(role="choose", arity=2, picks="look at the next digit", in_bounds=lambda v: _int(*v), check=lambda v, r: r == "look at the next digit"),
    "rnd.meth_halfway": dict(role="choose", arity=2, picks="find the halfway number", in_bounds=lambda v: _int(*v), check=lambda v, r: r == "find the halfway number"),
    "rnd.decide_up_half": _decision(lambda v: "round down" if v[0] == "<" else "round up", "round up", 1, lambda v: v[0] in ("<", "=", ">")),
    "rnd.decide_down_half": _decision(lambda v: "round down" if v[0] == "<" else "round up", "round down", 1, lambda v: v[0] in ("<", "=", ">")),
    "rnd.decide_up": _decision(lambda v: "round up" if v[0] >= 5 else "round down", "round up", 1, lambda v: _digit(v[0])),
    "rnd.decide_down": _decision(lambda v: "round up" if v[0] >= 5 else "round down", "round down", 1, lambda v: _digit(v[0])),
    # a card against the digit in the same place of the least (low) or greatest (high) number in the range
    "card.decide_fits_low": _decision(lambda v: "too small" if v[0] == "<" else "it fits", "it fits", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_too_small": _decision(lambda v: "too small" if v[0] == "<" else "it fits", "too small", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_fits_high": _decision(lambda v: "too big" if v[0] == ">" else "it fits", "it fits", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_too_big": _decision(lambda v: "too big" if v[0] == ">" else "it fits", "too big", 1, lambda v: v[0] in ("<", "=", ">")),

    # ---- stories: what to do with a remainder, as the clause says
    "rem.decide_round_up": _decision(lambda v: ("one more for what is left" if _leftover_kind(v[0]) == "must_fit" else "drop what is left") if v[1] > 0 else None,
                                     "one more for what is left", 2, lambda v: _leftover_kind(v[0]) is not None and _int(v[1])),
    "rem.decide_drop": _decision(lambda v: ("one more for what is left" if _leftover_kind(v[0]) == "must_fit" else "drop what is left") if v[1] > 0 else None,
                                 "drop what is left", 2, lambda v: _leftover_kind(v[0]) is not None and _int(v[1])),
    # the unknown of `k × ? = total` and `k + ? = total`, recalled (inputs: k, total)

    # ---- fractions
    "frac.decide_same": _decision(lambda v: _scale(v), "already the same", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_scale_one": _decision(lambda v: _scale(v), "scale one fraction", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_scale_both": _decision(lambda v: _scale(v), "use the product of the denominators", 2, lambda v: _int(*v) and min(v) >= 1),
    # which fraction is rewritten when one denominator is a multiple of the other: the one in the larger parts
    # (inputs: the two denominators; read off the values, so a decision, note 151 §5)
    "frac.decide_scale_first": _decision(lambda v: "scale the first" if v[1] % v[0] == 0 else "scale the second", "scale the first", 2,
                                         lambda v: _int(*v) and min(v) >= 1 and v[0] != v[1] and (v[1] % v[0] == 0 or v[0] % v[1] == 0)),
    "frac.decide_scale_second": _decision(lambda v: "scale the first" if v[1] % v[0] == 0 else "scale the second", "scale the second", 2,
                                          lambda v: _int(*v) and min(v) >= 1 and v[0] != v[1] and (v[1] % v[0] == 0 or v[0] % v[1] == 0)),
    # one whole cut into d equal parts is d/d (the result is the fraction, not the d it is read from)
    "frac.whole_as": dict(role="execute", arity=1, run=lambda v: [v[0], v[0]], in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100),
    "mix.decide_trade": _decision(lambda v: "trade a whole" if v[0] < v[1] else "subtract as is", "trade a whole", 2, lambda v: _int(*v)),
    "mix.decide_no_trade": _decision(lambda v: "trade a whole" if v[0] < v[1] else "subtract as is", "subtract as is", 2, lambda v: _int(*v)),
    "mix.decide_make_whole": _decision(lambda v: "make a whole" if v[0] >= v[1] else "keep the fraction", "make a whole", 2, lambda v: _int(*v) and v[1] >= 1),
    "mix.decide_keep": _decision(lambda v: "make a whole" if v[0] >= v[1] else "keep the fraction", "keep the fraction", 2, lambda v: _int(*v) and v[1] >= 1),
    # two fractions placed against one half (each "<", "=" or ">" one half): that settles the order when
    # they fall on different sides, or both are one half
    "frac.via_benchmark": dict(role="infer", arity=2, run=lambda v: _rel(_HALF[v[0]], _HALF[v[1]]),
                               in_bounds=lambda v: v[0] in _HALF and v[1] in _HALF and (v[0] != v[1] or v[0] == "=")),
    # how two fractions are compared, where both taught methods apply (inputs: the two numerators and
    # denominators): against one half, or over a common denominator (LOG item 40)
    # how mixed numbers are added or subtracted: wholes and parts separately, or each turned into parts
    # first (both are taught; LOG item 40). Either always works.
    "mix.meth_wholes": dict(role="choose", arity=None, picks="wholes and parts separately", in_bounds=lambda v: _int(*v),
                            check=lambda v, r: r == "wholes and parts separately"),
    "mix.meth_convert": dict(role="choose", arity=None, picks="turn each into parts", in_bounds=lambda v: _int(*v),
                             check=lambda v, r: r == "turn each into parts"),
    # a number to try where any number in a range will do (inputs: the bounds); whether it is in the
    # range is found by comparing it with them
    "cnt.choose": dict(role="recognize", arity=None, in_bounds=lambda v: _int(*v), check=lambda v, r: _int(r) and r >= 1,
                       accepted_runs=lambda v: [[1, None]]),
    # where any number in a range is an answer (review 3 M3): one past the bound, by counting, or a number
    # chosen and checked against the bounds. Either always works.
    # keep a chosen number or try another (inputs: its comparison with the lower bound, if any, then with the upper)
    "cnt.decide_keep": _decision(lambda v: "keep it" if v[-1] == "<" and (len(v) == 1 or v[0] == ">") else "try another", "keep it", None,
                                 lambda v: 1 <= len(v) <= 2 and all(x in ("<", ">", "=") for x in v)),
    "cnt.decide_try_again": _decision(lambda v: "keep it" if v[-1] == "<" and (len(v) == 1 or v[0] == ">") else "try another", "try another", None,
                                      lambda v: 1 <= len(v) <= 2 and all(x in ("<", ">", "=") for x in v)),
    "cnt.meth_next": dict(role="choose", arity=None, picks="count one past the bound", in_bounds=lambda v: _int(*v),
                          check=lambda v, r: r == "count one past the bound"),
    "cnt.meth_choose": dict(role="choose", arity=None, picks="choose a number and check it", in_bounds=lambda v: _int(*v),
                            check=lambda v, r: r == "choose a number and check it"),
    "frac.meth_half": dict(role="choose", arity=4, picks="compare each with one half", in_bounds=lambda v: _int(*v),
                           check=lambda v, r: r == "compare each with one half" and _half_settles(*v)),
    "frac.meth_one": dict(role="choose", arity=4, picks="compare each with one whole", in_bounds=lambda v: _int(*v),
                          check=lambda v, r: r == "compare each with one whole" and _one_settles(*v)),
    "frac.meth_gap": dict(role="choose", arity=4, picks="compare what each is short of a whole", in_bounds=lambda v: _int(*v),
                          check=lambda v, r: r == "compare what each is short of a whole" and _gap_applies(*v)),
    # the parts missing from a whole compared (input: their relation): the larger the piece missing, the
    # smaller the fraction (review 12 S-1)
    "frac.via_gap": dict(role="infer", arity=1, run=lambda v: {"<": ">", ">": "<", "=": "="}[v[0]], in_bounds=lambda v: v[0] in ("<", ">", "=")),
    # number cards: the card tried next, for the greatest (least) number, among those not yet tried in the place
    "card.largest_left": dict(role="recognize", arity=None, run=lambda v: max(v), in_bounds=lambda v: len(v) >= 2 and _digit(*v)),
    "card.smallest_left": dict(role="recognize", arity=None, run=lambda v: min(v), in_bounds=lambda v: len(v) >= 2 and _digit(*v)),
    # whether a bound of the range still limits the places below (input: the card against the bound's digit)
    # (one decision for either bound: the same feature, options and rule, the card equal to the bound's digit)
    "card.decide_binds": _decision(lambda v: "still binds" if v[0] == "=" else "no longer binds", "still binds", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_free": _decision(lambda v: "still binds" if v[0] == "=" else "no longer binds", "no longer binds", 1, lambda v: v[0] in ("<", "=", ">")),
    # the greatest number in the range has more places than the cards fill: it limits no place (input: the
    # count of cards against the bound's places; review 22 L-3)
    "card.decide_places_free": _decision(lambda v: "no longer binds" if v[0] == "<" else "still binds", "no longer binds", 1, lambda v: v[0] in ("<", "=", ">")),
    "frac.meth_numerators": dict(role="choose", arity=4, picks="compare the sizes of the parts", in_bounds=lambda v: _int(*v),
                                 check=lambda v, r: r == "compare the sizes of the parts" and _numerators_apply(*v)),
    # the same number of parts (inputs: the two denominators): the fewer the parts in a whole, the larger each
    "frac.via_numerators": dict(role="infer", arity=4, run=lambda v: _rel(v[3], v[1]), in_bounds=lambda v: _int(*v) and min(v) >= 1 and v[0] == v[2]),
    "frac.meth_common": dict(role="choose", arity=4, picks="use a common denominator", in_bounds=lambda v: _int(*v),
                             check=lambda v, r: r == "use a common denominator"),

    # ---- decimals
    "dec.read": dict(role="execute", arity=1, run=lambda v: _dec_read(v[0]),
                     in_bounds=lambda v: isinstance(v[0], str) and 1 <= len(str(v[0]).partition(".")[2]) <= 2 and _dec_read(v[0])[0] <= 99_999),
    # a decimal counted in tenths or hundredths: 1 is 10 tenths, 0.1 is 10 hundredths (inputs: the decimal, 10 or 100)
    "dec.in_units": dict(role="execute", arity=2, run=lambda v: _dec_units(v[0], v[1]),
                         in_bounds=lambda v: isinstance(v[0], str) and v[1] in (10, 100) and _dec_read(v[0])[1] != v[1] and _dec_units(v[0], v[1]) is not None and _dec_units(v[0], v[1]) <= 999),
    "dec.write": dict(role="execute", arity=2, run=lambda v: _dec_w(v[0], v[1]),
                      in_bounds=lambda v: _int(*v) and v[1] in (10, 100) and 0 <= v[0] <= 999),

    # ---- pictures: counting and reading
    "cnt.parts": dict(role="execute", arity=1, run=lambda v: v[0]["parts"], in_bounds=lambda v: _shape(v[0]) and 1 <= v[0]["parts"] <= 12),
    "cnt.shaded": dict(role="execute", arity=1, run=lambda v: v[0]["shaded"], in_bounds=lambda v: _shape(v[0]) and v[0]["parts"] <= 12 and 0 <= v[0]["shaded"] <= v[0]["parts"] * v[0].get("wholes", 1)),
    # a multiplicative comparison read as the operation that finds its unknown (inputs: its two known amounts):
    # k times as many as a is found by multiplying; the smaller amount, or how many times, by dividing
    "mcmp.find_larger": dict(role="recognize", arity=2, run=lambda v: "×", in_bounds=lambda v: True),
    "mcmp.find_smaller": dict(role="recognize", arity=2, run=lambda v: "÷", in_bounds=lambda v: True),
    "mcmp.find_times": dict(role="recognize", arity=2, run=lambda v: "÷", in_bounds=lambda v: True),
    # the nearest whole number to a quotient: one more when what is left is at least half the divisor
    # (inputs: the quotient, what is left, the divisor)
    "rnd.nearest_quotient": dict(role="infer", arity=3, run=lambda v: v[0] + (2 * v[1] >= v[2]), in_bounds=lambda v: _int(*v) and 0 <= v[1] < v[2]),
    # the least number of groups of a size holding a count: one more than the full groups when some are left
    # (inputs: the full groups, what is left)
    "rem.groups_to_hold": dict(role="infer", arity=2, run=lambda v: v[0] + (v[1] > 0), in_bounds=lambda v: _int(*v) and v[0] >= 0 and v[1] >= 0),
    # a number from 1 to 999 in words (input: the number); the words before "thousand" and after it joined
    "name.write": dict(role="execute", arity=1, run=lambda v: _words999(v[0]).split(), in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 999),
    "name.join": dict(role="execute", arity=None, run=lambda v: list(v[0]) + ["thousand"] + (list(v[1]) if len(v) == 2 else []),
                      in_bounds=lambda v: len(v) in (1, 2) and all(isinstance(x, list) for x in v) and v[0]),
    # a count's name followed by the size of its parts: "seventy-nine" and 100 is seventy-nine hundredths (inputs: the count's name, 10 or 100)
    "name.parts": dict(role="execute", arity=2, run=lambda v: list(v[0]) + [("tenth" if v[1] == 10 else "hundredth") + ("" if v[0] == ["one"] else "s")],
                       in_bounds=lambda v: isinstance(v[0], list) and v[0] and v[1] in (10, 100)),
    # a decimal written with k places, zeros added at its end (inputs: the decimal, k)
    "dec.pad": dict(role="execute", arity=2, run=lambda v: _dec_pad(v[0], v[1]),
                    in_bounds=lambda v: isinstance(v[0], str) and _re_ports.fullmatch(r"\d+(\.\d*)?", v[0]) is not None and _int(v[1]) and len(v[0].partition(".")[2]) <= v[1] <= 3),
    # whether one fraction of two wholes is the same amount (inputs: the fraction, the two wholes' sizes): only if the wholes are the same size
    "frac.same_amount_of": dict(role="infer", arity=3, run=lambda v: v[1] == v[2], in_bounds=lambda v: isinstance(v[0], list) and all(isinstance(x, str) for x in v[1:])),
    # the unit of a place (input: the place, counted from the ones as 0): the hundreds are 100
    "pv.unit_of_place": dict(role="execute", arity=1, run=lambda v: 10 ** v[0], in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 6),
    # the multiplication equation with the same numbers as a division equation "a ÷ b = c": "c × b = a" (input: the equation)
    "eq.related_product": dict(role="execute", arity=1, run=lambda v: (lambda a, b, c: f"{c} × {b} = {a}")(*_div_eq(v[0])),
                               in_bounds=lambda v: isinstance(v[0], str) and _div_eq(v[0]) is not None),
    # ---- a digit left blank in two numbers (the same digit in both)
    # a number with one blank digit in the place-value chart, the ones first, the blank as "_" (input: the number as written)
    "pv.split_blank": dict(role="execute", arity=1, run=lambda v: [c if c == "_" else int(c) for c in reversed(v[0].replace(",", ""))],
                           in_bounds=lambda v: isinstance(v[0], str) and _re_ports.fullmatch(r"[\d,_]+", v[0]) is not None and v[0].count("_") == 1),
    # the digits the blank can be (inputs: the two charts): 0 to 9, but not 0 where the blank is a number's first digit
    "cmp.blank_values": dict(role="recognize", arity=2, run=lambda v: list(range(1 if "_" in (v[0][-1], v[1][-1]) else 0, 10)),
                             in_bounds=lambda v: all(isinstance(x, list) and x for x in v)),
    # the blank against itself in one place: equal, whatever the digit (inputs: the two blanks)
    "cmp.same_blank": dict(role="infer", arity=2, run=lambda v: "=", in_bounds=lambda v: v[0] == v[1] == "_"),
    # the blank against a digit c in one place (inputs: the digits the blank may still be, c, the blank's number "a" or "b"):
    # digits above c settle it one way, digits below the other, and c itself leaves it open
    "cmp.blank_cases": dict(role="infer", arity=3, run=lambda v: _blank_cases(v[0], v[2], "a") if v[1] == "_" else _blank_cases(v[0], v[1], "b"),
                            in_bounds=lambda v: isinstance(v[0], list) and [v[1], v[2]].count("_") == 1 and _digit(v[2] if v[1] == "_" else v[1])),
    # every digit the blank can be with how the numbers compare (inputs: the digits, the cases found, and the
    # relation that settles the digits still open, if a later place settles them)
    "cmp.cases_join": dict(role="infer", arity=None, run=lambda v: _cases_join(v),
                           in_bounds=lambda v: isinstance(v[0], list) and len(v) >= 2),
    # ---- line plots: a plot is its marks, [[value, count], ...] in order along the line
    # an X put above a value on a line plot, beside any already there for the same value (inputs: the plot so far, if any, and the value)
    "plot.mark": dict(role="execute", arity=None, run=lambda v: _plot_mark(v[0] if len(v) == 2 else [], v[-1]),
                      in_bounds=lambda v: len(v) in (1, 2) and _amount_val(v[-1]) is not None and (len(v) == 1 or isinstance(v[0], list))),
    # the values at the two ends of a plot's marks (input: the plot): [least, greatest]
    "plot.ends": dict(role="recognize", arity=1, run=lambda v: [v[0][0][0], v[0][-1][0]], in_bounds=lambda v: isinstance(v[0], list) and v[0]),
    # the value with the tallest stack of marks (input: the plot)
    "plot.tallest": dict(role="recognize", arity=1, run=lambda v: max(v[0], key=lambda e: e[1])[0],
                         in_bounds=lambda v: isinstance(v[0], list) and len(v[0]) >= 1 and (len(v[0]) == 1 or sorted(e[1] for e in v[0])[-1] > sorted(e[1] for e in v[0])[-2])),
    # the finest part the measurements are written in (input: the measurements): [1, the largest denominator], or 1 for whole numbers
    "data.unit": dict(role="recognize", arity=1, run=lambda v: _finest(v[0]), in_bounds=lambda v: isinstance(v[0], list) and v[0]),
    # an equation's product and its two factors (input: a multiplication or division equation): [product, factor, factor]
    "eq.as_product": dict(role="recognize", arity=1, run=lambda v: _as_product(v[0]), in_bounds=lambda v: isinstance(v[0], str) and _as_product(v[0]) is not None),
    # whether two drawn wholes are the same size: the same shape, and sizes that look equal (inputs: the two models)
    "geo.same_whole": dict(role="recognize", arity=2, run=lambda v: v[0].get("shape") == v[1].get("shape") and len(v[0]["size"]) == len(v[1]["size"])
                           and all(abs(a - b) <= 0.03 * max(a, b) for a, b in zip(v[0]["size"], v[1]["size"])),
                           in_bounds=lambda v: all(isinstance(x, dict) and "size" in x for x in v)),
    # whether some term of a pattern made by adding the same amount each time has a parity (inputs: whether the first
    # term is even, whether the amount added is even, "even" or "odd"): an odd amount makes the terms take turns
    "pat.has_parity": dict(role="infer", arity=3, run=lambda v: (not v[1]) or (v[0] == (v[2] == "even")),
                           in_bounds=lambda v: isinstance(v[0], bool) and isinstance(v[1], bool) and v[2] in ("even", "odd")),
    # a letter in an equation replaced by its value (inputs: the equation as [left, right] trees, the letter, the value)
    "eq.put_value": dict(role="execute", arity=3, run=lambda v: _put_value(v[0], v[1], v[2]),
                         in_bounds=lambda v: isinstance(v[0], list) and isinstance(v[1], str) and _int(v[2])),
    # a multiplication equation c = k × b read as a comparison: c is k times as many as b (input: the equation): [c, k, b]
    "mcmp.from_equation": dict(role="recognize", arity=1, run=lambda v: _from_eq(v[0]), in_bounds=lambda v: isinstance(v[0], str) and _from_eq(v[0]) is not None),
    # some of the things listed, chosen to try (inputs: the things): any of them may be chosen; a check that follows keeps them or not
    "sel.choose": dict(role="recognize", arity=None, check=lambda v, r: isinstance(r, list) and len(r) >= 1 and all(r.count(x) <= v.count(x) for x in r),
                       in_bounds=lambda v: len(v) >= 2),
    # a length read off a ruler: the mark nearest the object's end (inputs: the object's length as drawn, the marks' spacing)
    "ruler.read": dict(role="recognize", arity=2, run=lambda v: _ruler(v[0], v[1]), in_bounds=lambda v: _amount_val(v[0]) is not None and _amount_val(v[1]) is not None and _amount_val(v[1]) > 0),
    # the pieces a drawn shape is cut into by its segments (input: the shape with its cutting segments)
    "geo.cut": dict(role="recognize", arity=1, run=lambda v: _cut(v[0]), in_bounds=lambda v: isinstance(v[0], dict) and _cut(v[0]) is not None),
    # whether a figure is made of a named segment or angle (inputs: the figure, the part): a segment drawn in it, or an
    # angle at a point where two of its segments meet
    "geo.has_part": dict(role="recognize", arity=2, run=lambda v: _has_part(v[0], v[1]), in_bounds=lambda v: isinstance(v[0], dict) and isinstance(v[1], list) and v[1][0] in ("segment", "angle")),
    # a + or − put between each two numbers in turn, chosen to try (inputs: the numbers): any signs may be chosen; a check follows
    "sel.signs": dict(role="recognize", arity=None, check=lambda v, r: isinstance(r, list) and len(r) == len(v) - 1 and all(x in ("+", "−") for x in r),
                      in_bounds=lambda v: len(v) >= 2),
    # numbers joined by signs, as an expression (inputs: the numbers, then the signs)
    "eq.with_signs": dict(role="execute", arity=None, run=lambda v: _with_signs(v), in_bounds=lambda v: len(v) >= 3 and isinstance(v[-1], list) and len(v[-1]) == len(v) - 2),
    # the amount a level on a scale shows (inputs: the labels as [mark, value] pairs, the amount each mark adds, the level
    # as a count of marks from zero): the label at or below it and the marks past that label
    "scale.read": dict(role="recognize", arity=3, run=lambda v: _scale_read(*v), in_bounds=lambda v: isinstance(v[0], list) and _int(v[2])),
    # the hour an hour hand shows: the number it has passed (input: where it points, in hours round the dial)
    "clock.hour_hand": dict(role="recognize", arity=1, run=lambda v: int(v[0]) or 12, in_bounds=lambda v: isinstance(v[0], (int, float)) and 0 <= v[0] < 13),
    # a rule written from its operation and amount (inputs: whether each term is the one before divided by k, and k)
    "pat.rule_div": dict(role="execute", arity=2, run=lambda v: f"÷ {v[1]}", in_bounds=lambda v: v[0] is True and _int(v[1])),
    # the name of a place in a count of hundredths, counted from the hundredths as 0 (inputs: the place, 100)
    "pv.place_name": dict(role="recognize", arity=2, run=lambda v: _DEC_PLACE[v[0]], in_bounds=lambda v: _int(v[0]) and v[1] == 100 and 0 <= v[0] < len(_DEC_PLACE)),
    # a digit the blank can be that makes a comparison true (inputs: every digit with how the numbers compare, the sign wanted)
    "cmp.pick_case": dict(role="recognize", arity=2, check=lambda v, r: [r, v[1]] in v[0], accepted_runs=lambda v: [[d, d] for d, r in v[0] if r == v[1]], in_bounds=lambda v: isinstance(v[0], list) and v[1] in ("<", ">", "=")),
    # one operation of a rule written from its sign and amount (inputs: "+", "−", "×" or "÷", the amount)
    # a pattern's rule written as its operation and amount: add d, take away d (input: the amount)
    "pat.rule_add": dict(role="execute", arity=1, run=lambda v: f"+ {v[0]}", in_bounds=lambda v: _int(v[0]) and v[0] >= 1),
    "pat.rule_sub": dict(role="execute", arity=1, run=lambda v: f"− {v[0]}", in_bounds=lambda v: _int(v[0]) and v[0] >= 1),
    # how many things are listed on the page (inputs: the things)
    "cnt.listed": dict(role="execute", arity=None, run=lambda v: len(v), in_bounds=lambda v: 1 <= len(v) <= 30),
    # the item at a place in a repeating unit (inputs: the unit, the place counted from 1)
    "seq.item_at": dict(role="execute", arity=2, run=lambda v: v[0][v[1] - 1], in_bounds=lambda v: isinstance(v[0], list) and _int(v[1]) and 1 <= v[1] <= len(v[0])),
    # the places an item holds in a repeating unit, counted from 1 (inputs: the unit, the item)
    "seq.places_of": dict(role="execute", arity=2, run=lambda v: [i + 1 for i, x in enumerate(v[0]) if x == v[1]],
                          in_bounds=lambda v: isinstance(v[0], list) and v[1] in v[0]),
    # whether two names (a kind, a word) are the same (inputs: the two)
    "test.same": dict(role="infer", arity=2, run=lambda v: v[0] == v[1], in_bounds=lambda v: all(isinstance(x, str) for x in v)),
    # ---- shapes, as seen in a drawing
    # pairs of sides that look parallel, or perpendicular (input: the drawn polygon)
    "geo.parallel_pairs": dict(role="recognize", arity=1, run=lambda v: _pairs_seen(v[0]["polygon"], "parallel"), in_bounds=lambda v: isinstance(v[0], dict) and "polygon" in v[0]),
    "geo.perpendicular_pairs": dict(role="recognize", arity=1, run=lambda v: _pairs_seen(v[0]["polygon"], "perpendicular"), in_bounds=lambda v: isinstance(v[0], dict) and "polygon" in v[0]),
    # whether all the sides look the same length (input: the drawn polygon)
    "geo.equal_sides": dict(role="recognize", arity=1, run=lambda v: _all_equal_seen(v[0]["polygon"]), in_bounds=lambda v: isinstance(v[0], dict) and "polygon" in v[0]),
    # the lines a figure folds onto itself along (input: the drawn figure)
    "geo.symmetry_lines": dict(role="recognize", arity=1, run=lambda v: _sym_lines(v[0]), in_bounds=lambda v: isinstance(v[0], dict)),
    # whether folding along a drawn line puts the figure on itself (inputs: the figure, the line)
    "geo.folds_on": dict(role="recognize", arity=2, run=lambda v: _sym_about(v[0], *v[1]), in_bounds=lambda v: isinstance(v[0], dict) and isinstance(v[1], list) and len(v[1]) == 2),
    # how two drawn sides or lines sit: parallel, perpendicular or neither (inputs: the two, each two points)
    "geo.relation": dict(role="recognize", arity=2, run=lambda v: _rel_seen(v[0], v[1]), in_bounds=lambda v: all(isinstance(x, list) and len(x) == 2 for x in v)),
    # whether a shape is of a named kind, from the attributes that define the kind, checked in order until one
    # fails (inputs: the kind, then each attribute found)
    "geo.is_kind": dict(role="infer", arity=None, run=lambda v: _is_kind(v), in_bounds=lambda v: v[0] in KIND_DEF and 1 <= len(v) - 1 <= len(KIND_DEF[v[0]])),
    # an attribute count of a drawn figure, seen (inputs: the figure, the attribute)
    "geo.attribute": dict(role="recognize", arity=2, run=lambda v: _shape_attr(v[0], v[1]), in_bounds=lambda v: isinstance(v[0], dict) and isinstance(v[1], str)),
    # whether a count meets a condition: a count, or [op, count] (inputs: the count, the condition)
    "test.meets": dict(role="infer", arity=2, run=lambda v: (v[0] != "many" or (isinstance(v[1], list) and v[1][0] in (">", ">="))) and (v[0] == "many" or (
        {">": v[0] > v[1][1], ">=": v[0] >= v[1][1], "<": v[0] < v[1][1], "<=": v[0] <= v[1][1], "=": v[0] == v[1][1]}[v[1][0]] if isinstance(v[1], list) else v[0] == v[1])),
                       in_bounds=lambda v: (_int(v[0]) or v[0] == "many") and (_int(v[1]) or isinstance(v[1], list))),
    # whether a count is more than zero (input: the count)
    "test.positive": dict(role="infer", arity=1, run=lambda v: v[0] > 0, in_bounds=lambda v: _int(v[0]) and v[0] >= 0),
    # a drawing on a grid of points: of a named kind, or with given attribute counts (input: the kind or counts)
    "draw.shape_of_kind": dict(role="execute", arity=1, run=lambda v: {"polygon": _draw_kind(v[0])}, in_bounds=lambda v: v[0] in _SIDES_OF),
    "draw.shape_with": dict(role="execute", arity=1, run=lambda v: {"polygon": _draw_with(v[0])}, in_bounds=lambda v: isinstance(v[0], dict) and _int(v[0].get("sides"))),
    # segments added on the grid so the figure has exactly k lines of symmetry (inputs: the segments, k)
    "draw.complete_symmetry": dict(role="execute", arity=2, run=lambda v: {"segments": _complete_sym(v[0]["segments"], v[1])},
                                   in_bounds=lambda v: isinstance(v[0], dict) and _int(v[1])),
    # the mirror image of a drawn half across a line (inputs: the half, the line)
    "draw.reflect": dict(role="execute", arity=2, run=lambda v: [[round(c, 1) for c in _reflect(q, *v[1])] for q in v[0]],
                         in_bounds=lambda v: isinstance(v[0], list) and isinstance(v[1], list) and len(v[1]) == 2),
    # a line drawn through a point of a line, perpendicular to it (input: the line)
    "draw.perpendicular": dict(role="execute", arity=1, run=lambda v: {"perpendicular_to": v[0]}, in_bounds=lambda v: isinstance(v[0], dict)),
    # the lines of symmetry of a named kind, recalled; the kind of every angle of a named kind
    "geo.symmetry_of_kind": dict(role="recognize", arity=1, run=lambda v: _SYM_OF_KIND[v[0]], in_bounds=lambda v: v[0] in _SYM_OF_KIND),
    "geo.angle_of_kind": dict(role="recognize", arity=1, run=lambda v: _ANGLE_OF_KIND[v[0]], in_bounds=lambda v: v[0] in _ANGLE_OF_KIND),
    # a triangle's kind from the kinds of its angles (inputs: the three kinds)
    "geo.triangle_kind": dict(role="infer", arity=3, run=lambda v: "right" if "right" in v else "obtuse" if "obtuse" in v else "acute",
                              in_bounds=lambda v: all(x in ("acute", "right", "obtuse") for x in v)),
    # whether a shape of a named kind can have attribute counts (inputs: the kind, the counts)
    "geo.can_have": dict(role="infer", arity=2, run=lambda v: _possible(v[0], v[1]), in_bounds=lambda v: v[0] in _SIDES_OF and isinstance(v[1], dict)),
    # a square's four sides, each the side given; a rhombus's too (inputs: the kind, the side)
    "geo.equal_sides_of": dict(role="recognize", arity=2, run=lambda v: [v[1]] * 4, in_bounds=lambda v: v[0] in ("square", "rhombus")),
    # sides a fold on a line puts on each other, so equal (inputs: the shape, the line)
    "geo.mirror_sides": dict(role="recognize", arity=2, run=lambda v: _mirror_pairs(v[0], v[1], loose=True), in_bounds=lambda v: isinstance(v[0], dict) and isinstance(v[1], list) and len(v[1]) == 2),
    # where a shape stated to have k lines of symmetry has them (inputs: the shape, k)
    "geo.stated_symmetry": dict(role="recognize", arity=2, run=lambda v: _best_axes(v[0], v[1]), in_bounds=lambda v: isinstance(v[0], dict) and _int(v[1]) and v[1] >= 1),
    # the opposite sides of a parallelogram (two pairs of parallel sides) are equal (input: the shape)
    "geo.opposite_equal": dict(role="recognize", arity=None, run=lambda v: (lambda o: [[o, o + 2], [o + 1, o + 3]])(0 if len(v) == 1 else sum(len(p) for p in v[0]["polygons"][:v[1]])),
                               in_bounds=lambda v: isinstance(v[0], dict) and (len(v) == 1 and len(v[0].get("polygon", [])) == 4 or len(v) == 2 and len(v[0]["polygons"][v[1]]) == 4)),
    # sides of congruent shapes that match (input: the drawing)
    "geo.congruent_sides": dict(role="recognize", arity=1, run=lambda v: _same_length_pairs(v[0]), in_bounds=lambda v: isinstance(v[0], dict) and "congruent" in v[0]),
    # the sides on a drawing's outline (input: the drawing)
    "geo.outline": dict(role="recognize", arity=1, run=lambda v: _outline_sides(v[0]), in_bounds=lambda v: isinstance(v[0], dict) and "polygons" in v[0]),
    # a rectangle of a by b drawn on a grid (inputs: a, b)
    "draw.rect": dict(role="execute", arity=2, run=lambda v: {"polygon": [[0, 0], [v[0], 0], [v[0], v[1]], [0, v[1]]]}, in_bounds=lambda v: _int(*v) and min(v) >= 1),
    # whether an expression for a perimeter names exactly a shape's side lengths (inputs: the lengths, the expression)
    "geo.lengths_match": dict(role="infer", arity=None, run=lambda v: _lengths_match(v[1:], v[0]), in_bounds=lambda v: len(v) >= 2 and isinstance(v[0], str)),
    # whether two sides of a polygon meet at a corner (inputs: the two sides' places, the number of sides)
    "geo.adjacent": dict(role="recognize", arity=3, run=lambda v: (v[1] - v[0]) % v[2] in (1, v[2] - 1), in_bounds=lambda v: _int(*v) and v[2] >= 3),
    # ---- angles
    # an angle's kind from its measure: acute below 90, right at 90, obtuse between, straight at 180
    "ang.kind": dict(role="recognize", arity=1, run=lambda v: _kind_exact(v[0]), in_bounds=lambda v: _int(v[0]) and 0 < v[0] <= 180),
    # an angle's kind as seen in a drawing, against a square corner (inputs: the drawing, and the angle's name or
    # the corner's place where the drawing has several)
    "ang.kind_seen": dict(role="recognize", arity=None, run=lambda v: _kind(_deg(v[0]["rays"][0][0], v[0]["rays"][0][1], v[0]["rays"][1][1])) if len(v) == 1
                          else _kind(_named_angle(v[0], v[1])) if isinstance(v[1], str) else _kind(_corner(v[0]["polygon"], v[1])),
                          in_bounds=lambda v: isinstance(v[0], dict) and len(v) in (1, 2)),
    # the corners of a drawn polygon, counted
    "cnt.corners": dict(role="execute", arity=1, run=lambda v: len(v[0]["polygon"]), in_bounds=lambda v: isinstance(v[0], dict) and isinstance(v[0].get("polygon"), list)),
    # whether a drawing is an angle: two rays (or sides) from one shared endpoint
    "geo.is_angle": dict(role="recognize", arity=1, run=lambda v: _is_angle(v[0]), in_bounds=lambda v: isinstance(v[0], dict)),
    # a protractor read where a ray crosses the scale on which the other ray reads 0 (inputs: the two rays' readings)
    "ang.read_scale": dict(role="execute", arity=2, run=lambda v: v[1], in_bounds=lambda v: _int(*v) and v[0] == 0 and 0 <= v[1] <= 180),
    # the measure a protractor laid on a drawn angle shows (input: the drawn angle)
    "ang.read_protractor": dict(role="execute", arity=1, run=lambda v: v[0]["d"], in_bounds=lambda v: isinstance(v[0], dict) and _int(v[0].get("d"))),
    # a ray drawn from a ray's endpoint so the two make an angle of d° (input: d)
    "draw.angle": dict(role="execute", arity=1, run=lambda v: {"angle": v[0]}, in_bounds=lambda v: _int(v[0]) and 0 < v[0] < 360),
    # a straight angle is 180°; the minute hand turns a full turn in 60 minutes, the hour hand in 12 hours
    "ang.straight_is": dict(role="recognize", arity=1, run=lambda v: 180, in_bounds=lambda v: v[0] == "straight"),
    "clock.minutes_in_turn": dict(role="recognize", arity=1, run=lambda v: 60, in_bounds=lambda v: v[0] == "minute_hand"),
    "clock.hours_in_turn": dict(role="recognize", arity=1, run=lambda v: 12, in_bounds=lambda v: v[0] == "hour_hand"),
    # a clock time read as hours and minutes (input: the time as written)
    "clock.read": dict(role="execute", arity=1, run=lambda v: list(_clock(v[0])), in_bounds=lambda v: isinstance(v[0], str) and ":" in v[0]),
    # a time written from hours and minutes (inputs: the hours, the minutes)
    "clock.write": dict(role="execute", arity=2, run=lambda v: f"{v[0]}:{v[1]:02d}", in_bounds=lambda v: _int(*v) and 1 <= v[0] <= 12 and 0 <= v[1] <= 59),
    # a ray between two other rays makes an angle on each side of it (input: the measure)
    "ang.sides_of_ray": dict(role="recognize", arity=1, run=lambda v: 2, in_bounds=lambda v: _int(v[0]) and 0 < v[0] < 180),
    # the gaps between two marks of a number line, counted (inputs: the two marks, counted from the line's left end)
    "line.gaps": dict(role="execute", arity=2, run=lambda v: v[1] - v[0], in_bounds=lambda v: _int(*v) and 0 <= v[0] < v[1] <= 40),
    # a model of n/d drawn: wholes cut into d equal parts, n of them shaded, as many wholes as the parts fill
    # (inputs: n and d, and the number of wholes where it is more than one)
    "draw.frac_model": dict(role="execute", arity=None, run=lambda v: {"wholes": v[2] if len(v) == 3 else 1, "parts": v[1], "shaded": v[0]},
                            in_bounds=lambda v: len(v) in (2, 3) and _int(*v) and v[1] >= 1 and 0 <= v[0] <= v[1] * (v[2] if len(v) == 3 else 1)),
    # k equal groups of an amount, drawn (inputs: k and the amount in each)
    "draw.groups": dict(role="execute", arity=2, run=lambda v: {"groups": v[0], "each": v[1]}, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 20),
    # the groups of a drawing of equal groups, counted
    "cnt.groups": dict(role="execute", arity=1, run=lambda v: v[0]["groups"], in_bounds=lambda v: isinstance(v[0], dict) and _int(v[0].get("groups"))),
    "cnt.items": dict(role="execute", arity=1, run=lambda v: len(v[0]), in_bounds=lambda v: isinstance(v[0], list) and 1 <= len(v[0]) <= 12),
    "cnt.intervals": dict(role="execute", arity=1, run=lambda v: v[0]["intervals"], in_bounds=lambda v: isinstance(v[0], dict) and 1 <= v[0].get("intervals", 0) <= 20),
    "cnt.level": dict(role="execute", arity=1, run=lambda v: v[0]["level"], in_bounds=lambda v: isinstance(v[0], dict) and 1 <= v[0].get("intervals", 0) <= 20 and 0 <= v[0].get("level", -1) <= v[0]["intervals"]),

    # ---- measurement and geometry
    "unit.factor": dict(role="execute", arity=2, run=lambda v: _UNIT_FACTOR.get((v[0], v[1])),
                        in_bounds=lambda v: (v[0], v[1]) in _UNIT_FACTOR),
    "unit.compare": dict(role="infer", arity=2, run=lambda v: _rel(*[{"mm": 1, "cm": 10, "m": 1000, "km": 1_000_000}[u] for u in v]),
                         in_bounds=lambda v: all(u in ("mm", "cm", "m", "km") for u in v)),
    "ang.full_turn": dict(role="recognize", arity=1, run=lambda v: 360, in_bounds=lambda v: v[0] == "circle"),
    # a protractor read on the scale that is 0 where the base ray points: the inner scale for a base ray pointing
    # right, the outer for one pointing left (inputs: the reading where the other ray crosses, the base's side)
    "ang.read_inner": dict(role="execute", arity=2, run=lambda v: v[0]["inner"],
                           in_bounds=lambda v: isinstance(v[0], dict) and {"inner", "outer"} <= set(v[0]) and v[1] == "right"),
    "ang.read_outer": dict(role="execute", arity=2, run=lambda v: v[0]["outer"],
                           in_bounds=lambda v: isinstance(v[0], dict) and {"inner", "outer"} <= set(v[0]) and v[1] == "left"),
    "ang.is_straight": dict(role="recognize", arity=1, run=lambda v: abs(v[0]["rays"][0] - v[0]["rays"][1]) == 180,
                            in_bounds=lambda v: isinstance(v[0], dict) and isinstance(v[0].get("rays"), list) and len(v[0]["rays"]) == 2),
    # the named figures, from what the figure is drawn with: point, line, line segment, ray, angle
    "geo.name_figure": dict(role="recognize", arity=1, run=lambda v: _figure_name(v[0]),
                           in_bounds=lambda v: isinstance(v[0], dict) and _figure_name(v[0]) is not None),
    # the sides of a shape: from its name, or from its four sides written out when they are all equal (a square
    # found as a rectangle, LOG item 78)
    "geo.side_count": dict(role="recognize", arity=1, run=lambda v: {"triangle": 3, "square": 4, "rectangle": 4}.get(v[0]),
                           in_bounds=lambda v: v[0] in ("triangle", "square", "rectangle")),
    # a rectangle whose length and width are equal is a square (inputs: its length and width; LOG item 79)
    "geo.is_square": dict(role="recognize", arity=2, run=lambda v: "square", in_bounds=lambda v: _int(*v) and v[0] == v[1] >= 1),
    # ten hundredths make a tenth (tenths as hundredths in reverse; LOG item 78): a count of hundredths, a multiple of ten, as tenths
    "pv.hundredths_as_tenths": dict(role="execute", arity=1, run=lambda v: v[0] // 10, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 999_990 and v[0] % 10 == 0),

    # ---- number names
    "name.periods": dict(role="execute", arity=1, run=lambda v: _periods(v[0]), in_bounds=lambda v: isinstance(v[0], list) and v[0] and all(isinstance(x, str) for x in v[0])),
    "name.read": dict(role="execute", arity=1, run=lambda v: _read999(v[0]), in_bounds=lambda v: _read999(v[0]) is not None),

    # ---- factors
    "fac.one": dict(role="execute", arity=1, run=lambda v: [1, v[0]], in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100),
    # a pair of factors recalled as a times fact (both at most 10)
    # prime when the factors written are only 1 and the number (input: the factors written, smallest first)
    "fac.is_prime": dict(role="infer", arity=None, run=lambda v: len(v) == 2 and v[0] == 1 and v[1] > 1,
                         in_bounds=lambda v: len(v) >= 2 and _int(*v) and v[0] == 1 and v == sorted(set(v))),
    # the route to a different rectangle (inputs: the area and the sides shown)
    "rect.meth_one": dict(role="choose", arity=3, picks="1 by the area", in_bounds=lambda v: _int(*v) and v[1] * v[2] == v[0], check=lambda v, r: r == "1 by the area"),
    "rect.meth_recall": dict(role="choose", arity=3, picks="recall a times fact", in_bounds=lambda v: _int(*v) and v[1] * v[2] == v[0],
                             check=lambda v, r: r == "recall a times fact" and any(v[0] % j == 0 and v[0] // j <= 10 and j not in (v[1], v[2]) for j in range(2, 11))),
    "rect.meth_divide": dict(role="choose", arity=3, picks="choose a side and divide", in_bounds=lambda v: _int(*v) and v[1] * v[2] == v[0], check=lambda v, r: r == "choose a side and divide"),
    # a square's side from its area, recalled (input: the area): the number that times itself makes it
    "mul.square_fact": dict(role="execute", arity=1, run=lambda v: _isqrt(v[0]),
                            in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100 and _isqrt(v[0]) ** 2 == v[0]),
    # every pair its check accepts is right, and an item takes any of them (P §7.16 rule 13, decision 2026-12-01
    # "Items are playgrounds"); a written worked solution recalls the pair with the least factor above 1, or 1
    # and the number where it has no other (theory/128 §4)
    "fac.recall_pair": dict(role="recognize", arity=1, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100,
                            pick=lambda v: next(([a, v[0] // a] for a in [*range(2, 11), 1] if v[0] % a == 0 and a <= v[0] // a <= 10), None),
                            check=lambda v, r: isinstance(r, list) and len(r) == 2 and _int(*r) and 1 <= r[0] <= r[1] <= 10 and r[0] * r[1] == v[0],
                            options=lambda v: [[a, v[0] // a] for a in range(1, 11) if v[0] % a == 0 and a <= v[0] // a <= 10]),
    # a side chosen to try (input: the area): any whole number from 2 to 9
    "fac.pick_side": dict(role="recognize", arity=1, in_bounds=lambda v: _int(*v),
                          check=lambda v, r: _int(r) and _SIDE[0] <= r <= _SIDE[1], accepted_runs=lambda v: [list(_SIDE)],
                          options=lambda v: list(range(_SIDE[0], _SIDE[1] + 1))),
    "fac.decide_pair": _decision(lambda v: "write the pair" if v[0] else "go on", "write the pair", 1, lambda v: isinstance(v[0], bool)),
    "fac.decide_go_on": _decision(lambda v: "write the pair" if v[0] else "go on", "go on", 1, lambda v: isinstance(v[0], bool)),
    # inputs: the number to try next and the partner of the last pair found; stop when it reaches that
    # partner, or when the times tables are done (10; numbers below 100, LOG item 29)
    "fac.decide_try": _decision(lambda v: "try it" if v[0] < v[1] and (v[0] < 10 or v[0] * v[0] <= v[2]) else "stop", "try it", 3, lambda v: _int(*v) and 2 <= v[0] and v[1] <= v[2] <= 100),
    "fac.decide_stop": _decision(lambda v: "try it" if v[0] < v[1] and (v[0] < 10 or v[0] * v[0] <= v[2]) else "stop", "stop", 3, lambda v: _int(*v) and 2 <= v[0] and v[1] <= v[2] <= 100),

    # ---- equations
    # an equation written from a relation, one key per form (review 9 M-5; §7.15 item 13):
    # `total ÷ k = n`, `whole − k = n` (the letter alone on the right) …
    # an equation for a missing factor or part, the letter for the unknown (inputs: total or whole, the known
    # factor or part, the letter). Any correct form is the step: `total ÷ k = x` and `k × x = total` take the
    # same inputs to an equation of the same relation, so they are one schema (P §7.3 "Ingredients"; LOG item 89)
    "eq.write_quotient": dict(role="execute", arity=3, in_bounds=lambda v: _int(v[0], v[1]) and isinstance(v[2], str),
                              check=lambda v, r: r in prod_forms(v[0], v[1], v[2]), options=lambda v: prod_forms(v[0], v[1], v[2])),
    "eq.write_difference": dict(role="execute", arity=3, in_bounds=lambda v: _int(v[0], v[1]) and isinstance(v[2], str),
                                check=lambda v, r: r in sum_forms(v[0], v[1], v[2]), options=lambda v: sum_forms(v[0], v[1], v[2])),
    # … or a product with its value found: `a × b = p`
    # … or a product with a letter for its value: `a × b = n` (inputs: a, b, the letter)
    "eq.write_total": dict(role="execute", arity=3, run=lambda v: f"{v[0]} × {v[1]} = {v[2]}", in_bounds=lambda v: _int(v[0], v[1]) and isinstance(v[2], str),
                           accepts=lambda v, r: r in prod_forms(v[2], v[0], v[1])),
    "eq.write_product": dict(role="execute", arity=3, run=lambda v: f"{v[0]} × {v[1]} = {v[2]}", in_bounds=lambda v: _int(*v) and v[0] * v[1] == v[2],
                             accepts=lambda v, r: r in prod_forms(v[2], v[0], v[1])),
    # a sum of fractions with its value: `a/d + b/d = s/d` (inputs: a, b, s, d)
    "eq.write_frac_sum": dict(role="execute", arity=4, run=lambda v: f"{v[0]}/{v[3]} + {v[1]}/{v[3]} = {v[2]}/{v[3]}", in_bounds=lambda v: _int(*v) and v[0] + v[1] == v[2] and v[3] >= 1,
                             accepts=lambda v, r: r in sum_forms(f"{v[2]}/{v[3]}", f"{v[0]}/{v[3]}", f"{v[1]}/{v[3]}")),
    # d/d of a whole is 1 whole (inputs: the parts, the parts in a whole)
    # a count of parts of size 1/d named as a fraction: the parts keep their size (inputs: the count, d)
    # a count of parts of size 1/d written as a fraction, the count over d: a learner can write it upside
    # down (4/3 for 3 fourths), so it is a unit, not base (LOG item 8)
    "frac.of_parts": dict(role="infer", arity=2, run=lambda v: [v[0], v[1]], in_bounds=lambda v: _int(*v) and v[0] >= 0 and v[1] >= 2),
    # whether two fractions' numerators are the same, or one fraction must be scaled to make them so
    # (inputs: the two numerators; review 11 S-2)
    "frac.decide_num_same": _decision(_num_scale, "already the same", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_num_scale": _decision(_num_scale, "scale one fraction", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_num_scale_both": _decision(_num_scale, "use the product of the numerators", 2, lambda v: _int(*v) and min(v) >= 1),
    # which fraction is scaled when one numerator is a multiple of the other: the one with fewer parts
    # (inputs: the two numerators; read off the values, so a decision, note 151 §5)
    "frac.decide_num_scale_first": _decision(lambda v: "scale the first" if v[1] % v[0] == 0 else "scale the second", "scale the first", 2,
                                             lambda v: _int(*v) and min(v) >= 1 and v[0] != v[1] and (v[1] % v[0] == 0 or v[0] % v[1] == 0)),
    "frac.decide_num_scale_second": _decision(lambda v: "scale the first" if v[1] % v[0] == 0 else "scale the second", "scale the second", 2,
                                              lambda v: _int(*v) and min(v) >= 1 and v[0] != v[1] and (v[1] % v[0] == 0 or v[0] % v[1] == 0)),
    "frac.as_whole": dict(role="infer", arity=2, run=lambda v: 1, in_bounds=lambda v: _int(*v) and v[0] == v[1] >= 1),
    # a straight angle measures 180° (input: the clause that names it)
    "ang.straight": dict(role="recognize", arity=1, run=lambda v: 180, in_bounds=lambda v: _part(v[0]) and any(a.get("named") == "straight" for a in v[0]["asks"])),
    # a decimal model: a grid cut into 10 or 100 equal parts, some shaded, read as tenths or hundredths
    "dec.read_model": dict(role="execute", arity=1, run=lambda v: [v[0]["shaded"], v[0]["parts"]], in_bounds=lambda v: _shape(v[0]) and v[0]["parts"] in (10, 100) and 0 <= v[0]["shaded"] <= v[0]["parts"] * v[0].get("wholes", 1)),
    # a card put in its place, with the checks or decisions that let it go there (review 9 L-2)
    # inputs: the card and the cards not yet placed (it among them); the checks or decisions that let it go here
    # are steps it waits on (`after`), not inputs; the result is the card and its place, counted from the ones (cards fill the places from the
    # highest down, so the place is one less than the number of cards not yet placed, whatever the number of
    # cards; review 24 M-3). Up to seven cards, the places pv.split writes.
    "card.put": dict(role="execute", arity=None, run=lambda v: [v[0], len(_card_left(v)) - 1],
                     in_bounds=lambda v: _digit(v[0]) and 2 <= len(_card_left(v)) <= 7 and v[0] in _card_left(v)
                     and len(v) == 1 + len(_card_left(v))),
    # the unit a perimeter or an area is measured in, from the clause that gives the side lengths' unit; an area's
    # unit is the square of the length unit, one piece ({"square": unit}), not the words "square inches"
    "unit.perimeter": dict(role="recognize", arity=1, run=lambda v: v[0]["unit"], in_bounds=lambda v: _part(v[0]) and isinstance(v[0].get("unit"), str)),
    "unit.area": dict(role="recognize", arity=1, run=lambda v: {"square": v[0]["unit"]}, in_bounds=lambda v: _part(v[0]) and isinstance(v[0].get("unit"), str)),
}

for _sit in PATTERN:
    PRODUCTIONS[f"rel.{_sit}"] = _relation(_sit)
# a rectangle's perimeter (input: its four sides): add the four, or add a length and a width and double
# the sum (2 × (l + w)); either always works (LOG item 46)
_PERIM = lambda v: isinstance(v[0], list) and len(v[0]) == 4 and v[0][0] == v[0][2] and v[0][1] == v[0][3]
PRODUCTIONS["meth.add_sides"] = dict(role="choose", arity=1, picks="add the four sides", in_bounds=_PERIM,
                                     check=lambda v, r: r == "add the four sides")
PRODUCTIONS["meth.twice_each"] = dict(role="choose", arity=1, picks="double each side and add", in_bounds=_PERIM,
                                      check=lambda v, r: r == "double each side and add")
PRODUCTIONS["meth.double_sum"] = dict(role="choose", arity=1, picks="double a length plus a width", in_bounds=_PERIM,
                                      check=lambda v, r: r == "double a length plus a width")
# a whole less several known parts (input: the relation's known quantities, the whole first)
_SEVERAL = lambda v: len(v) >= 3 and _int(*v)
PRODUCTIONS["meth.subtract_each"] = dict(role="choose", arity=None, picks="take each away in turn", in_bounds=_SEVERAL,
                                         check=lambda v, r: r == "take each away in turn")
PRODUCTIONS["meth.add_known_first"] = dict(role="choose", arity=None, picks="add the known parts first", in_bounds=_SEVERAL,
                                           check=lambda v, r: r == "add the known parts first")
# equal groups of two kinds with the same count (n at p1 and n at p2; inputs: the three clauses): multiply
# each and add, or add the prices and multiply once (the distributive property; LOG item 52)
_TWO = lambda v: len(v) == 3 and all(_part(x) for x in v)
PRODUCTIONS["meth.each_then_add"] = dict(role="choose", arity=3, picks="multiply each, then add", in_bounds=_TWO,
                                         check=lambda v, r: r == "multiply each, then add")
PRODUCTIONS["meth.combine_first"] = dict(role="choose", arity=3, picks="add the prices, then multiply once", in_bounds=_TWO,
                                         check=lambda v, r: r == "add the prices, then multiply once" and _same_count(v))
PRODUCTIONS["rel.same_count"] = dict(role="recognize", arity=3, in_bounds=_TWO,
                                     check=lambda v, r: _same_count(v) and r == [v[0]["asks"][0]["q"][0], v[0]["asks"][0]["q"][1], v[1]["asks"][0]["q"][1]],
                                     options=lambda v: [[v[0]["asks"][0]["q"][0], v[0]["asks"][0]["q"][1], v[1]["asks"][0]["q"][1]]] if _same_count(v) else [])
# the same number of times several amounts (inputs: the count and the amounts): add the amounts and
# multiply once, or multiply each and add (the distributive property; LOG item 54)
PRODUCTIONS["meth.sum_first"] = dict(role="choose", arity=None, picks="add them, then multiply", in_bounds=lambda v: len(v) >= 3 and _part(v[0]) and _int(*v[1:]),
                                     check=lambda v, r: r == "add them, then multiply")
PRODUCTIONS["meth.times_each"] = dict(role="choose", arity=None, picks="multiply each, then add", in_bounds=lambda v: len(v) >= 3 and _part(v[0]) and _int(*v[1:]),
                                      check=lambda v, r: r == "multiply each, then add")
# the order of several numbers (inputs: the numbers): line them up by place, or insert them one by one
PRODUCTIONS["ord.meth_line_up"] = dict(role="choose", arity=None, picks="line them up", in_bounds=lambda v: len(v) >= 2 and _int(*v),
                                       check=lambda v, r: r == "line them up")
PRODUCTIONS["ord.meth_insert"] = dict(role="choose", arity=None, picks="insert them one by one", in_bounds=lambda v: len(v) >= 2 and _int(*v),
                                      check=lambda v, r: r == "insert them one by one")
PRODUCTIONS["geo.rect_sides"] = dict(role="recognize", arity=None, in_bounds=lambda v: len(v) >= 1 and _part(v[0]), check=_rect_sides,
                                     options=lambda v: [list(o) for a in v[0]["asks"] for f in _fills(a["q"], _found(v))
                                                        for o in itertools.permutations(f) if _rect_sides(v, list(o))])
# a rectangle's four sides from a length and a width already found (review 12 M-3): two of each
PRODUCTIONS["geo.rect_sides_from"] = dict(role="recognize", arity=2, in_bounds=lambda v: all(_int(x) and x >= 1 or isinstance(x, list) for x in v),
                                          run=lambda v: [v[0], v[1], v[0], v[1]])
for _q in PATTERN_OF_QTY:
    PRODUCTIONS[_q] = dict(role="recognize", arity=2, in_bounds=lambda v: _int(*v) and min(v) >= 1,
                           check=lambda v, r, _q=_q: r == [INVERSE[PATTERN_OF_QTY[_q]], *v],
                           options=lambda v, _q=_q: [[INVERSE[PATTERN_OF_QTY[_q]], *v]])
# equal rows of a number with none left over (input: the clause): the number of rows and the number in each
# row are a factor pair of it, so the row sizes are its factors (review 12 M-2)
PRODUCTIONS["rel.arrays"] = dict(role="recognize", arity=1, in_bounds=lambda v: _part(v[0]),
                                 check=lambda v, r: any(a["situation"] == "arrays" and r == a["q"][0] for a in v[0]["asks"]),
                                 options=lambda v: [a["q"][0] for a in v[0]["asks"] if a["situation"] == "arrays"],
                                 accepted_runs=lambda v: [[a["q"][0], a["q"][0]] for a in v[0]["asks"] if a["situation"] == "arrays" and _int(a["q"][0])])
# accepted_runs: a check type with whole-number responses states the whole numbers its check accepts, as runs
# [lo, hi] (hi None: no end), so a field's accepted count over its whole language is exact (note 15 §7.18 rule 8;
# tools/translate.py reproduces the runs against the check on the board and at every run's ends)

# B is read from the `base` reasons (procedure/construct.py base_of)
BASE = {k for k, p in PRODUCTIONS.items() if p.get("base")}
READERS = set()


def _isqrt(n):
    return round(n ** 0.5)


# ---- checkers. The sampled families' checkers are in checkers.py, beside this file: the step library names no
# sampled problem (note 147 C5). Here are the checkers of the problems every skill poses.
CHECKERS = {}


# ---- single-step problems (anchors written where missing, P step 4): the result of one production on given inputs
def gives(prod, vals, r):
    """Is r a correct response of the production on vals: any form it `accepts` (the factors or addends in
    either order, thirteenth review), else its run's result, else its check."""
    if "accepts" in prod:
        return bool(prod["accepts"](vals, r))
    return same(prod["run"](vals), r) if "run" in prod else bool(prod["check"](vals, r))


def same(a, b):
    """Equal as responses: a yes or no is not a number (Python's True == 1 is not the learner's), at any depth."""
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b


def _one_step(prod):
    def chk(g, p, r):
        return gives(prod, [g[f"in{i}"] for i in range(len(g))], r)
    return chk

for _k, _v in PRODUCTIONS.items():
    CHECKERS[f"step:{_k}"] = _one_step(_v)


def _where_step(name):
    """A where-step's single-step problem (family step:aux:<method>:<inputs> or step:aux:<operation>, note 151 §5): the
    work so far is on the page and the operation's inputs are to be chosen; a choice is accepted when the
    operation on it gives what it gives on the inputs the method chooses (the problem's params)."""

    def value(g, ref):
        kind, _, rest = ref.partition(":")
        if kind == "place":         # a column heading: its place
            return int(rest)
        k, _, comp = rest.partition("#")
        return g[k][int(comp)] if comp else g[k]

    def chk(g, p, r):
        return where_ok(p["rule"], [value(g, ref) for ref in p["inputs"]], r)
    return chk


def _whole(*v):
    return all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in v)


# an operation the methods' text calls by its fact, whose form the values pick (tools/teacher.py `@helper`):
# where it applies, on any whole numbers, and what it gives
OPERATIONS = {
    "add.fact": (lambda v: _whole(*v), lambda v: v[0] + v[1]),
    "sub.fact": (lambda v: _whole(*v) and v[0] >= v[1], lambda v: v[0] - v[1]),
    "mul.fact": (lambda v: _whole(*v), lambda v: v[0] * v[1]),
    "div.fact": (lambda v: _whole(*v) and v[1] >= 1 and v[0] % v[1] == 0, lambda v: v[0] // v[1]),
    "cmp.digits": (lambda v: _whole(*v), lambda v: _rel(*v)),
    "test.divides": (lambda v: _whole(*v) and v[1] >= 1, lambda v: v[0] % v[1] == 0),
}


def sum_forms(w, a, x):
    """Every way to write that a and x make w (any valid form passes, fourteenth review)."""
    return {f"{w} − {a} = {x}", f"{w} − {x} = {a}", f"{a} + {x} = {w}", f"{x} + {a} = {w}",
            f"{x} = {w} − {a}", f"{w} = {a} + {x}", f"{w} = {x} + {a}"}


def prod_forms(p, a, x):
    """Every way to write that a times x is p."""
    return {f"{p} ÷ {a} = {x}", f"{p} ÷ {x} = {a}", f"{a} × {x} = {p}", f"{x} × {a} = {p}",
            f"{x} = {p} ÷ {a}", f"{p} = {a} × {x}", f"{p} = {x} × {a}"}


def where_applies(rule, vals):
    """Does the operation the method did (`rule`, in whatever form these inputs give it) apply to vals?"""
    if rule in OPERATIONS:
        return len(vals) == 2 and OPERATIONS[rule][0](vals)
    try:
        prod = PRODUCTIONS.get(canonical(rule, vals))
        return prod is not None and ("in_bounds" not in prod or bool(prod["in_bounds"](vals)))
    except Exception:
        return False


def where_ok(rule, vals, r):
    """Is r what the operation the method did (`rule`, in whatever form these inputs give it) gives on vals,
    with vals inside that form's bounds? A choice of inputs the operation does not apply to is wrong, whatever
    a formula would return on them (eleventh review)."""
    if rule in OPERATIONS:          # an operation in whatever form the values give it
        applies, result = OPERATIONS[rule]
        return len(vals) == 2 and applies(vals) and same(result(vals), r)
    try:
        rule = canonical(rule, vals)
        prod = PRODUCTIONS.get(rule)
        if prod is None or ("in_bounds" in prod and not prod["in_bounds"](vals)):
            return False
        return gives(prod, vals, r)
    except Exception:       # inputs the operation cannot read
        return False


class _Checkers(dict):
    """The checkers by name; a where-step's is made from its name (its keys come from the traces)."""
    def get(self, k, d=None):
        if k.startswith("step:aux:"):
            return _where_step(k)
        # a choice's problem is named by the option it picks (P naming rule 3); it is checked by its decision
        if k.startswith("step:") and "=" in k and k not in self:
            return super().get(k.partition("=")[0], d)
        return super().get(k, d)


CHECKERS = _Checkers(CHECKERS)


# ---- one decision, one production (note 77 rules 1 and 3; decision "A computed decision is one unit,
# keyed by its feature"). A choose production with a run is typed by (choose, goal, feature, option set):
# the option picked is its result, not its key. These groups were registered one production per option
# (picks) and are one test each; the first name stands for the group.
ONE_DECISION = {
    'card.decide_places_free': ['card.decide_places_free'],
    'dist.decide_from_candidate': ['dist.decide_from_candidate', 'dist.decide_from_number'],
    'add.decide_carry': ['add.decide_carry', 'add.decide_no_carry'],
    'card.decide_fits_high': ['card.decide_fits_high', 'card.decide_too_big'],
    'card.decide_fits_low': ['card.decide_fits_low', 'card.decide_too_small'],
    'card.decide_binds': ['card.decide_binds', 'card.decide_free'],
    'cmp.decide_keep': ['cmp.decide_keep', 'cmp.decide_take'],
    'cmp.decide_more_places': ['cmp.decide_more_places', 'cmp.decide_same_places'],
    'cmp.decide_next_place': ['cmp.decide_next_place', 'cmp.decide_settled'],
    'cnt.decide_keep': ['cnt.decide_keep', 'cnt.decide_try_again'],
    'div.decide_divide': ['div.decide_divide', 'div.decide_zero'],
    'fac.decide_go_on': ['fac.decide_go_on', 'fac.decide_pair'],
    'fac.decide_stop': ['fac.decide_stop', 'fac.decide_try'],
    'frac.decide_num_same': ['frac.decide_num_same', 'frac.decide_num_scale', 'frac.decide_num_scale_both'],
    'frac.decide_same': ['frac.decide_same', 'frac.decide_scale_both', 'frac.decide_scale_one'],
    'frac.decide_scale_first': ['frac.decide_scale_first', 'frac.decide_scale_second'],
    'frac.decide_num_scale_first': ['frac.decide_num_scale_first', 'frac.decide_num_scale_second'],
    'ins.decide_here': ['ins.decide_here', 'ins.decide_lower'],
    'mix.decide_keep': ['mix.decide_keep', 'mix.decide_make_whole'],
    'mix.decide_no_trade': ['mix.decide_no_trade', 'mix.decide_trade'],
    'mix.decide_wholes_differ': ['mix.decide_wholes_differ', 'mix.decide_wholes_equal'],
    'ord.decide_next_place': ['ord.decide_next_place', 'ord.decide_settled'],
    'pv.decide_no_term': ['pv.decide_no_term', 'pv.decide_term'],
    'rem.decide_drop': ['rem.decide_drop', 'rem.decide_round_up'],
    'rnd.decide_down': ['rnd.decide_down', 'rnd.decide_up'],
    'rnd.decide_down_half': ['rnd.decide_down_half', 'rnd.decide_up_half'],
    'sub.decide_lend_here': ['sub.decide_lend_here', 'sub.decide_look_further'],
    'sub.decide_no_regroup': ['sub.decide_no_regroup', 'sub.decide_regroup'],
}
# each option's production -> (the decision, the option): the reasons are written per option
# and the ports per production, under these names
MERGED = {}
for _canon, _members in ONE_DECISION.items():
    for _m in _members:
        MERGED[_m] = (_canon, PRODUCTIONS[_m]["picks"])
    PRODUCTIONS[_canon] = {k: v for k, v in PRODUCTIONS[_canon].items() if k != "picks"}
    for _m in _members[1:]:
        del PRODUCTIONS[_m]
# Declared finite input domains (note 77, "The declared input domain"; note 137): every input tuple the step
# takes, where each input is a symbol from a finite set (a relation sign, a truth value, a side, a digit). The
# tuples are the carrier's values that the production's bounds admit (construct.finite_units refuses any other).
PRODUCTIONS["cnt.decide_keep"]["domain"] = [[a] for a in "<=>"] + [[a, b] for a in "<=>" for b in "<=>"]
_CARRIERS = {"sign": ["<", "=", ">"], "truth": [True, False], "side": ["left", "right"], "digit": list(range(10))}
for _rule, (_carrier, _arity) in {
        "card.decide_places_free": ("sign", 1), "card.decide_fits_high": ("sign", 1), "card.decide_fits_low": ("sign", 1),
        "card.decide_binds": ("sign", 1), "cmp.decide_keep": ("sign", 1),
        "cmp.decide_more_places": ("sign", 1), "cmp.decide_next_place": ("sign", 1), "dist.decide_from_candidate": ("sign", 1),
        "frac.via_gap": ("sign", 1), "ins.decide_here": ("sign", 1), "mix.decide_wholes_differ": ("sign", 1),
        "rnd.decide_down_half": ("sign", 1),
        "test.relation": ("sign", 2), "fac.decide_go_on": ("truth", 1),
        "logic.and": ("truth", 2), "logic.and_not": ("truth", 2),
        "pv.decide_no_term": ("digit", 1), "sub.decide_lend_here": ("digit", 1), "test.ends_0_or_5": ("digit", 1)}.items():
    _p = PRODUCTIONS[_rule]
    PRODUCTIONS[_rule]["domain"] = [list(t) for t in itertools.product(_CARRIERS[_carrier], repeat=_arity)
                                    if _p.get("in_bounds", lambda v: True)(list(t))]

# Steps whose input is a symbol of a finite carrier on D (note 128 §4, resolved 2026-12-03): each takes only
# the values the carrier has, so its whole domain is declared and note 137 decides how it is posed.
#   a digit: the digit cleared, tested for even, read for rounding, or moved up a place as ten more
for _rule in ("pv.zero_out", "test.even", "rnd.decide_down", "pv.add_ten"):
    PRODUCTIONS[_rule]["domain"] = [[d] for d in range(10) if PRODUCTIONS[_rule]["in_bounds"]([d])]
#   a double recalled as a fact: a digit, as mul.fact's operands are (a larger number is not doubled from memory, LOG item 82)
PRODUCTIONS["mul.double"]["domain"] = [[n] for n in range(10)]
#   a square fact recalled: the squares of the times table, 1 × 1 to 10 × 10
PRODUCTIONS["mul.square_fact"]["domain"] = [[n * n] for n in range(1, 11)]
#   where each fraction falls against one half, a sign each
PRODUCTIONS["frac.via_benchmark"]["domain"] = [[a, b] for a in "<=>" for b in "<=>" if PRODUCTIONS["frac.via_benchmark"]["in_bounds"]([a, b])]
#   two metric length units; one unit's factor to the next smaller
PRODUCTIONS["unit.compare"]["domain"] = [[a, b] for a in ("mm", "cm", "m", "km") for b in ("mm", "cm", "m", "km")]
PRODUCTIONS["unit.factor"]["domain"] = [list(k) for k in _UNIT_FACTOR]
#   a shape named by its sides
PRODUCTIONS["geo.side_count"]["domain"] = [["triangle"], ["square"], ["rectangle"]]
#   the unit of a place (10 to 1,000,000), halved to find the halfway mark
PRODUCTIONS["pv.half_unit"]["domain"] = [[10 ** k] for k in range(1, 7)]
#   the digits of the places a chart's numbers leave empty: two to six places (the widest chart D shows
#   holds six, pv.count_places)
PRODUCTIONS["pv.all_zero"]["domain"] = [[0] * k for k in range(2, 7)]

# test.zero asks whether anything is left over when a number is shared into groups of a trial divisor; every
# trial divisor is below 10 (fac.decide_try tries partners under 10; the leftovers of division by a digit are
# less than the digit), so what is left is 0 to 8 (note 137 §5)
PRODUCTIONS["test.zero"]["domain"] = [[v] for v in range(9)]

# ---- steps that work on what the problem gives (P step 2): a word the problem states is a given, and a test
# whose criterion the question fixes is a skill of its own, so no step takes a word the problem never shows
# whether a relation found is one fixed criterion (input: the relation): at least, more than, less than
for _w, _say in (("at_least", "at least"), ("at_most", "at most"), ("greater", "more than"), ("less", "less than")):
    PRODUCTIONS[f"test.{_w}"] = dict(role="infer", arity=1, run=lambda v, _w=_w: v[0] in _REL_WORDS[_w],
                                     in_bounds=lambda v: v[0] in ("<", ">", "="), domain=[[a] for a in "<=>"])
# whether a corner of a drawn polygon is of one kind, seen against a square corner (inputs: the drawing, the corner)
for _k in ("right", "acute", "obtuse"):
    PRODUCTIONS[f"ang.is_{_k}"] = dict(role="recognize", arity=2, run=lambda v, _k=_k: _kind(_corner(v[0]["polygon"], v[1])) == _k,
                                       in_bounds=lambda v: isinstance(v[0], dict) and isinstance(v[0].get("polygon"), list)
                                       and _int(v[1]) and 0 <= v[1] < len(v[0]["polygon"]))
# whether a shape is of one kind, from the attributes that define the kind, found in order until one fails
# (inputs: each attribute found); each kind's definition is a skill of its own
for _k in KIND_DEF:
    PRODUCTIONS[f"geo.is_{_k}"] = dict(role="infer", arity=None, run=lambda v, _k=_k: _is_kind([_k, *v]),
                                       in_bounds=lambda v, _k=_k: 1 <= len(v) <= len(KIND_DEF[_k]))
# the most exact name of a drawn shape among triangle, right triangle, quadrilateral, rectangle and square, from its
# sides, its square corners and (for four sides) whether they are all equal (inputs: those counts, in that order)
_NAME_ORDER = ("right_triangle", "triangle", "square", "rectangle", "quadrilateral")


def _shape_name(v):
    for k in _NAME_ORDER:
        preds = KIND_DEF[k]
        vals = {"sides": v[0], "right": v[1] if len(v) > 1 else None, "equal": v[2] if len(v) > 2 else None}
        if all(vals[a] is not None and p(vals[a]) for a, p in preds):
            return k
    return None


PRODUCTIONS["geo.name_shape"] = dict(role="infer", arity=None, run=_shape_name,
                                     in_bounds=lambda v: 2 <= len(v) <= 3 and _int(v[0], v[1]) and v[0] in (3, 4)
                                     and (len(v) == 3) == (v[0] == 4 and v[1] == 4) and (len(v) == 2 or isinstance(v[2], bool)))
# a rectangle's area is its length times its width: the two to multiply (inputs: the length and the width)
PRODUCTIONS["geo.area_factors"] = dict(role="recognize", arity=2, run=lambda v: [v[0], v[1]],
                                       in_bounds=lambda v: all(_int(x) and x >= 1 or (isinstance(x, list) and len(x) in (2, 3)) for x in v))
# whether two drawn sides look parallel (inputs: the two, each two points)
PRODUCTIONS["geo.are_parallel"] = dict(role="recognize", arity=2, run=lambda v: _rel_seen(v[0], v[1]) == "parallel",
                                       in_bounds=lambda v: all(isinstance(x, list) and len(x) == 2 for x in v))
# none of several meets the test: every test failed, or the search found nothing (inputs: the tests, or what
# the search found)
PRODUCTIONS["sel.none"] = dict(role="infer", arity=None, run=lambda v: "none" if v == [[]] or not any(v) else None,
                               in_bounds=lambda v: v == [[]] or (len(v) >= 1 and all(isinstance(x, bool) for x in v)))
# a length that is not given and cannot be found from the marks: the amount asked for cannot be found (inputs: the
# tests that failed to find it)
PRODUCTIONS["ans.cannot"] = dict(role="infer", arity=None, run=lambda v: "cannot" if not any(v) else None,
                                 in_bounds=lambda v: len(v) >= 1 and all(isinstance(x, bool) for x in v))
# a side's length cannot be found: it has no label, and no side it is equal to (through the stated facts, in a
# chain) has one (inputs: the sides' labels, the side, then each list of equal pairs the facts give)
def _length_unknown(v):
    labels, i, pairs = v[0], v[1], [p for ps in v[2:] for p in ps]
    seen, todo = {i}, [i]
    while todo:
        a = todo.pop()
        for x, y in pairs:
            for b, c in ((x, y), (y, x)):
                if b == a and c not in seen:
                    seen.add(c)
                    todo.append(c)
    return "cannot" if all(labels[k] in (None, "?") for k in seen) else None


PRODUCTIONS["geo.length_unknown"] = dict(role="infer", arity=None, run=_length_unknown,
                                         in_bounds=lambda v: len(v) >= 2 and isinstance(v[0], list) and _int(v[1]) and 0 <= v[1] < len(v[0])
                                         and all(isinstance(ps, list) and all(isinstance(p, list) and len(p) == 2 for p in ps) for ps in v[2:]))
# the next smaller unit a unit is told in, as in "1 gal is 4 qt" (input: the larger unit)
_SMALLER = {a: b for a, b in _UNIT_FACTOR}
PRODUCTIONS["unit.smaller"] = dict(role="recognize", arity=1, run=lambda v: _SMALLER[v[0]], in_bounds=lambda v: v[0] in _SMALLER,
                                   domain=[[u] for u in _SMALLER])

# ---- port sorts (note 69 §5; procedure/construct.py 'port sorts'): the sort of carrier each input takes
# A sort is the shape of a value as the display carries it. Each production's signatures are the sorts its
# in_bounds admits, as its steps use them in the bank and in the families' draws over Θ; a variadic tail
# takes one or more of its sort.
import re as _re_ports
SORTS = {
    'truth': lambda x: isinstance(x, bool),
    'number': lambda x: (isinstance(x, int) and not isinstance(x, bool)) or (isinstance(x, str) and bool(_re_ports.fullmatch(r'\d+', x))),
    'decimal': lambda x: isinstance(x, str) and bool(_re_ports.fullmatch(r'\d*\.\d+', x)),
    'fraction': lambda x: isinstance(x, str) and bool(_re_ports.fullmatch(r'\d+/\d+', x)),
    'word': lambda x: isinstance(x, str) and not _re_ports.fullmatch(r'\d+|\d*\.\d+|\d+/\d+', x),
    'numbers': lambda x: isinstance(x, (list, tuple)) and all(isinstance(y, int) and not isinstance(y, bool) for y in x),
    'words': lambda x: isinstance(x, (list, tuple)) and len(x) > 0 and all(isinstance(y, str) for y in x),
    'table': lambda x: isinstance(x, (list, tuple)) and len(x) > 0 and not all(isinstance(y, (int, str)) and not isinstance(y, bool) for y in x),
    'clause': lambda x: isinstance(x, dict) and 'asks' in x,
    'figure': lambda x: isinstance(x, dict) and 'asks' not in x and set(x) != {'square'},
    # a square unit of area, the square of a length unit (unit.area)
    'area_unit': lambda x: isinstance(x, dict) and set(x) == {'square'} and isinstance(x['square'], str),
    # an amount: a whole number, a fraction [n, d] or a mixed number [w, n, d]
    'amount': lambda x: (isinstance(x, int) and not isinstance(x, bool)) or (isinstance(x, list) and len(x) in (2, 3)
                                                                         and all(isinstance(y, int) and not isinstance(y, bool) for y in x)),
    # an amount with its unit, as the problem writes it: ['qty', amount, unit]
    'quantity': lambda x: isinstance(x, list) and len(x) == 3 and x[0] == 'qty' and isinstance(x[2], str),
}
# a value of any sort: what an answer states, or a value carried to another place unchanged
SORTS['value'] = lambda x, _s=dict(SORTS): any(t(x) for t in _s.values())
PORTS = {
    'add.decide_carry': [["number"]],
    'add.decide_no_carry': [["number"]],
    'add.carry': [["number"]],
    'add.digit_on': [["number", "number"]],
    'add.fact': [["number", "number"]],
    'ang.full_turn': [["word"]],
    'ang.is_straight': [["figure"]],
    'ang.read_inner': [["figure", "word"]],
    'ang.read_outer': [["figure", "word"]],
    'ang.straight': [["clause"]],
    'ans.state': [["number", "area_unit"], ["decimal*"], ["number", "number", "word*"], ["number", "numbers", "word*"], ["number", "numbers*"], ["number", "word*"], ["number*"], ["numbers", "number", "word*"], ["numbers", "numbers", "word*"], ["numbers*"], ["word", "number*"], ["word*"]],
    'card.decide_fits_high': [["word"]],
    'card.decide_fits_low': [["word"]],
    'card.decide_binds': [["word"]],
    'card.decide_free': [["word"]],
    'card.decide_places_free': [["word"]],
    'card.decide_too_big': [["word"]],
    'card.decide_too_small': [["word"]],
    'card.largest_left': [["number*"]],
    'card.put': [["number", "number*"]],
    'card.smallest_left': [["number*"]],
    'cmp.decide_keep': [["word"]],
    'cmp.decide_more_places': [["word"]],
    'cmp.decide_next_place': [["word"]],
    'cmp.decide_same_places': [["word"]],
    'cmp.decide_settled': [["word"]],
    'cmp.decide_take': [["word"]],
    'cmp.digits': [["number", "number"]],
    'cnt.choose': [["number*"]],
    'cnt.decide_keep': [["word*"]],
    'cnt.decide_try_again': [["word{1,2}"]],
    'cnt.intervals': [["figure"]],
    'cnt.items': [["numbers"], ["table"]],
    'cnt.level': [["figure"]],
    'cnt.meth_choose': [["number*"]],
    'cnt.meth_next': [["number*"]],
    'cnt.next': [["number"]],
    'cnt.parts': [["figure"]],
    'cnt.prev': [["number"]],
    'cnt.shaded': [["figure"]],
    'copy': [["number"]],
    'dec.in_units': [["decimal", "number"], ["number", "number"]],
    'dec.read': [["decimal"]],
    'dec.read_model': [["figure"]],
    'dec.write': [["number", "number"]],
    'dist.decide_from_candidate': [["word"]],
    'dist.decide_from_number': [["word"]],
    'div.decide_divide': [["number", "number"]],
    'div.decide_zero': [["number", "number"]],
    'div.fact': [["number", "number"]],
    'div.one': [["number", "number"]],
    'div.qdigit': [["number", "number"]],
    'div.self': [["number", "number"]],
    'eq.write_difference': [["number", "number", "word"]],
    'eq.write_frac_sum': [["number", "number", "number", "number"]],
    'eq.write_product': [["number", "number", "number"]],
    'eq.write_quotient': [["number", "number", "word"]],
    'eq.write_total': [["number", "number", "word"]],
    'fac.decide_go_on': [["truth"]],
    'fac.decide_pair': [["truth"]],
    'fac.decide_stop': [["number", "number", "number"]],
    'fac.decide_try': [["number", "number", "number"]],
    'fac.is_prime': [["number*"]],
    'fac.one': [["number"]],
    'fac.pick_side': [["number"]],
    'fac.recall_pair': [["number"]],
    'frac.as_whole': [["number", "number"]],
    'frac.cmp_like': [["word", "number", "number"]],
    'frac.decide_num_same': [["number", "number"]],
    'frac.decide_num_scale': [["number", "number"]],
    'frac.decide_num_scale_both': [["number", "number"]],
    'frac.decide_num_scale_first': [["number", "number"]],
    'frac.decide_num_scale_second': [["number", "number"]],
    'frac.decide_same': [["number", "number"]],
    'frac.decide_scale_first': [["number", "number"]],
    'frac.decide_scale_second': [["number", "number"]],
    'frac.decide_scale_both': [["number", "number"]],
    'frac.decide_scale_one': [["number", "number"]],
    'frac.meth_common': [["number", "number", "number", "number"]],
    'frac.meth_find_scale': [["number", "number", "number"]],
    'frac.meth_gap': [["number", "number", "number", "number"]],
    'frac.meth_half': [["number", "number", "number", "number"]],
    'frac.meth_numerators': [["number", "number", "number", "number"]],
    'frac.meth_one': [["number", "number", "number", "number"]],
    'frac.meth_tenths': [["number", "number", "number"]],
    'frac.of_parts': [["number", "number"]],
    'frac.via_benchmark': [["word", "word"]],
    'frac.via_gap': [["word"]],
    'frac.via_numerators': [["number", "number", "number", "number"]],
    'frac.whole_as': [["number"]],
    'geo.is_square': [["number", "number"]],
    'geo.name_figure': [["figure"]],
    'geo.rect_sides': [["clause", "clause", "number*"], ["clause*"], ["number*"]],
    'geo.side_count': [["word"]],
    'ins.decide_here': [["word"]],
    'ins.decide_lower': [["word"]],
    'logic.and': [["truth", "truth"]],
    'logic.and_not': [["truth", "truth"]],
    'meth.add_known_first': [["number*"]],
    'meth.add_sides': [["numbers"]],
    'meth.combine_first': [["clause", "clause", "clause"]],
    'meth.double_sum': [["numbers"]],
    'meth.each_then_add': [["clause", "clause", "clause"]],
    'meth.subtract_each': [["number*"]],
    'meth.sum_first': [["clause", "number*"]],
    'meth.times_each': [["clause", "number*"]],
    'meth.twice_each': [["numbers"]],
    'mix.decide_keep': [["number", "number"]],
    'mix.decide_make_whole': [["number", "number"]],
    'mix.decide_no_trade': [["number", "number"]],
    'mix.decide_trade': [["number", "number"]],
    'mix.decide_wholes_differ': [["word"]],
    'mix.decide_wholes_equal': [["word"]],
    'mix.meth_convert': [["number*"]],
    'mix.meth_wholes': [["number*"]],
    'mul.double': [["number"]],
    'mul.fact': [["number", "number"]],
    'mul.one': [["number", "number"]],
    'mul.zero': [["number", "number"]],
    'div.zero': [["number", "number"]],
    'mul.square_fact': [["number"]],
    'name.periods': [["words"]],
    'name.read': [["words"]],
    'ord.by_digit': [["number*"]],
    'ord.by_places': [["number*"]],
    'ord.decide_next_place': [["numbers"]],
    'ord.decide_settled': [["numbers"]],
    'ord.meth_insert': [["number*"]],
    'ord.meth_line_up': [["number*"]],
    'ord.next': [["number", "number", "number", "number", "numbers*"], ["number", "number", "number", "numbers*"], ["number", "number", "numbers*"]],
    'ord.place': [["number", "number", "number", "number", "word*"], ["number", "number", "number", "word*"], ["number", "number", "word*"], ["word*"], ["number", "number", "number", "number", "number", "word*"], ["numbers", "numbers", "word*"], ["numbers", "numbers", "numbers", "word*"]],
    'pv.add_ten': [["number"]],
    'pv.all_zero': [["number*"]],
    'pv.bring_down': [["number*"]],
    'pv.combine': [["number*"]],
    'pv.compose': [["number*"]],
    'pv.count_places': [["numbers"]],
    'pv.decide_no_term': [["number"]],
    'pv.decide_term': [["number"]],
    'pv.div10': [["number*"]],
    'pv.half_unit': [["number"]],
    'pv.ones': [["number"]],
    'pv.place_of': [["numbers", "number"]],
    'pv.place_ratio': [["number", "number"]],
    'pv.split': [["number"]],
    'pv.tens_count': [["number"]],
    'pv.place_of_unit': [["number"]],
    'pv.tenths_as_hundredths': [["number"]],
    'pv.hundredths_as_tenths': [["number"]],
    'pv.times_pow10': [["number", "number"]],
    'pv.term': [["number", "number"]],
    'name.thousand': [["number"]],
    'pv.unit_product': [["number", "number"]],
    'pv.units_in': [["number", "number"]],
    'pv.zero_out': [["number"]],
    'rect.meth_divide': [["number", "number", "number"]],
    'rect.meth_one': [["number", "number", "number"]],
    'rect.meth_recall': [["number", "number", "number"]],
    'rel.add_to_make': [["clause", "number*"]],
    'rel.area': [["clause*"]],
    'rel.area_side': [["clause*"]],
    'rel.arrays': [["clause"]],
    'rel.equal_groups_total': [["clause", "clause", "number*"], ["clause", "number*"], ["clause*"], ["number*"]],
    'rel.times_as_many': [["clause", "clause", "number*"], ["clause", "number*"], ["clause*"], ["number*"]],
    'rel.equation_addend': [["clause*"]],
    'rel.how_many_groups': [["clause", "clause", "number*"], ["clause*"], ["number*"], ["clause", "clause", "clause", "number*"]],
    'rel.join': [["clause", "clause", "clause", "number*"], ["clause", "number*"], ["clause*"], ["clause", "clause", "number*"]],
    'rel.missing_part': [["clause", "number*"], ["clause*"]],
    'rel.perimeter': [["clause", "clause", "numbers*"], ["clause", "numbers*"]],
    'rel.same_count': [["clause", "clause", "clause"]],
    'rel.share_equally': [["clause", "clause", "number*"], ["clause*"], ["number*"]],
    'rel.square_area': [["clause*"]],
    'rel.square_perimeter': [["clause", "clause", "number*"], ["number*"]],
    'rel.square_side': [["clause", "number*"]],
    'rel.take_away': [["clause", "number*"], ["clause*"], ["clause", "clause", "number*"]],
    'rem.decide_drop': [["clause", "number"]],
    'rem.decide_round_up': [["clause", "number"]],
    'rnd.decide_down': [["number"]],
    'rnd.decide_down_half': [["word"]],
    'rnd.decide_up': [["number"]],
    'rnd.decide_up_half': [["word"]],
    'rnd.meth_digit': [["number", "number"]],
    'rnd.meth_halfway': [["number", "number"]],
    'sub.decide_lend_here': [["number"]],
    'sub.decide_look_further': [["number"]],
    'sub.decide_no_regroup': [["number", "number"]],
    'sub.decide_regroup': [["number", "number"]],
    'sub.fact': [["number", "number"]],
    'sub.self': [["number", "number"]],
    'test.divides': [["number", "number"]],
    'test.ends_0': [["number"]],
    'test.ends_0_or_5': [["number"]],
    'test.equal': [["number", "number"]],
    'test.even': [["number"]],
    'test.relation': [["word", "word"]],
    'test.zero': [["number"]],
    'unit.area': [["clause"]],
    'unit.compare': [["word", "word"]],
    'unit.factor': [["word", "word"]],
    'unit.perimeter': [["clause"]],
    'qty.groups_total': [["number", "number"]],
    'qty.share': [["number", "number"]],
    'qty.how_many': [["number", "number"]],
    'geo.rect_sides_from': [["number", "number"]],
}
# the answer states any value, and a value carried to another place keeps its sort; a count of items counts any
# list; a value placed in order is any amount, the relations found on the way after it
PORTS['ans.state'] = PORTS['ans.state'] + [["value*"]]
PORTS['copy'] = PORTS['copy'] + [["value"]]
PORTS['cnt.items'] = PORTS['cnt.items'] + [["words"]]
PORTS['ord.place'] = PORTS['ord.place'] + [["amount{1,None}", "word*"]]
PORTS.update({f"test.{w}": [["word"]] for w in ("at_least", "at_most", "greater", "less")})
PORTS.update({f"ang.is_{k}": [["figure", "number"]] for k in ("right", "acute", "obtuse")})
PORTS.update({f"geo.is_{k}": [["truth" if a == "equal" else "number" for a, _ in KIND_DEF[k][:n]] for n in range(1, len(KIND_DEF[k]) + 1)]
              for k in KIND_DEF})
PORTS['geo.name_shape'] = [["number", "number"], ["number", "number", "truth"]]
PORTS['geo.are_parallel'] = [["table", "table"]]
PORTS['geo.area_factors'] = [["amount", "amount"]]
PORTS['sel.none'] = [["truth*"], ["numbers"]]
PORTS['ans.cannot'] = [["truth*"]]
PORTS['geo.length_unknown'] = [["value", "number"], ["value", "number", "value*"]]
PORTS['unit.smaller'] = [["word"]]
PORTS['pat.rule_add'] = PORTS['pat.rule_sub'] = [["number"]]
for _k, _sigs in PORTS.items():
    _to = MERGED.get(_k, (_k,))[0]
    PRODUCTIONS[_to]['ports'] = PRODUCTIONS[_to].get('ports', []) + [s for s in _sigs if s not in PRODUCTIONS[_to].get('ports', [])]


# ---- registry equivalences (note 35 L1: aliases only under declared registry equivalences), read by
# tools/translate.py --record into translation.json (same_task, why) and by procedure/dag.py. Kept here,
# in a kernel file, so that a declaration needs a decision (review dag-builder-review-3 R3-1).
# None declared: under ruling 10 no family is a node, so no containment cycle between families calls for one.
SAME_TASK = {}


# ---- cases the sources teach separately (P "Find skills by solving problems": "A case is a skill of its own only
# when the sources teach its extra step separately and set exercises just for it"). Keyed as procedure/cases.json
# names each case ("<skill's family> | <extra step's family>"), each "separate" or "inside": the verdicts of a
# reader of the sources who reports only verdicts, so the skill side never sees the sources (CLAUDE.md "Keep out
# of view"). A case with no verdict stays inside its skill and is listed in cases.json.
# ---- skills only one collected problem has (P "A skill isn't one problem's quirk": not a skill of the subject
# "unless the subject's material teaches it in its own right"). Keyed as procedure/quirks.json names each skill
# ("<family>" or "<family> by <method>"), each "own" (the material teaches that kind of problem in its own right
# and sets exercises for it) or "quirk": the verdicts of a reader of the sources who reports only verdicts. A
# skill with no verdict stays and is listed in quirks.json.
QUIRKS = {
    "angles_on_ray(d)": "own",
    "budget_left(budget,count,price)": "quirk",
    "clock_read(clock,period)": "quirk",
    "clue_puzzle(among,names,order,relations,unit)": "quirk",
    "collections_total(xs)": "own",
    "collections_total_vs(limit,xs)": "own",
    "comparison_sets_true(sets)": "own",
    "convert(q,to,unit)#4": "quirk",
    "count_right_angles(shape)": "own",
    "crossing_lines_angles(d)": "quirk",
    "data_count_at(data,v)": "own",
    "data_precision(data)": "quirk",
    "data_trim_range(data,k,r)": "quirk",
    "dec_model_make(x) by each tenth is ten hundredths": "quirk",
    "digits_number_rounding(choose,digits,t,u,which)": "quirk",
    "draw_perpendicular(line)": "own",
    "equations_for_groups_among(equations,k,x)": "own",
    "equations_for_steps_among(sets,situation)": "own",
    "equiv_test(x,y)#2": "quirk",
    "expr_compare(left,right)#2 by turn each into parts (2)": "quirk",
    "expr_compare(left,right)#2 by turn each into parts (3)": "quirk",
    "first_differing_place(a,b)": "quirk",
    "forms_match_among(pairs)": "own",
    "frac_difference(x,y)#6 by turn each into parts": "own",
    "frac_order(xs)": "quirk",
    "frac_vs_benchmark(b,x)#3": "own",
    "full_groups_of_total(size,xs)": "quirk",
    "has_parallel(shape)": "own",
    "hour_turn(end,start)": "quirk",
    "make_with_units(all_used,units,x)": "quirk",
    "measure_between(a,b,unit)": "quirk",
    "measure_greatest(xs)": "quirk",
    "measure_with_ruler(length,marks,unit)": "own",
    "minute_turn(amount,unit)#2": "quirk",
    "minutes_for_minute_turn(d)": "own",
    "minutes_for_turn(d,start)": "own",
    "missing_digits_fill(digits,statements)": "quirk",
    "missing_subtrahend(a,d)": "quirk",
    "missing_tenths_numerator(a,s)": "quirk",
    "model_comparisons_correct(pairs,x,y)": "quirk",
    "model_decimal_among(model,xs)": "own",
    "model_equiv_among(model,xs)": "own",
    "models_as_hundredths_sum(hundredths,tenths)": "own",
    "more_by(d,n)": "quirk",
    "nearest_among(x,xs)#2": "quirk",
    "nl_locate(line,x)#7 by turn each into parts": "quirk",
    "nl_read(line)#3": "own",
    "odd_factor_count_upto(n)": "quirk",
    "pattern_term_parity(n,terms)": "quirk",
    "per_each_total(each,n)#2": "own",
    "perimeter_expr_match(exprs,shapes)": "quirk",
    "perimeter_from_attributes(shape)#4": "own",
    "perimeter_from_attributes(shape)#6": "own",
    "perimeter_from_attributes(shape,unit)": "own",
    "perimeter_of_kind(shape,side)": "own",
    "product(a,b,known)": "own",
    "repeat_pattern_meet(a,after,b)": "quirk",
    "round_to_both(targets)": "own",
    "rule_pattern_terms(k,rule,terms)": "quirk",
    "same_fraction_different_wholes(wholes,x)": "quirk",
    "scale_read(labels,level,marks_every,unit)": "quirk",
    "shape_cut_kind(shape)": "quirk",
    "shapes_with_attributes(of,shapes)#4": "own",
    "shapes_with_attributes(of,shapes)#8": "own",
    "shapes_with_attributes(of,shapes)#9": "own",
    "side_from_perimeter_attributes(P,shape)#5": "own",
    "start_gain_loss(gain,loss,start)#2 by turn each into parts": "quirk",
    "sum_vs(limit,xs)#6": "quirk",
    "sums_compare(xs,ys) by turn each into parts (3)": "quirk",
    "sums_compare(xs,ys)": "quirk",
    "symmetric_outline_enough(half,have,unit) by turn each into parts": "quirk",
    "symmetric_outline_enough(half,have,unit)": "quirk",
    "symmetry_line_test(figure,line)": "own",
    "times_as_many(a,k)#2": "quirk",
    "whole_between(a,b)": "quirk",
}


CASES = {
    "angle_classify_parts(parts) | sum_many(xs)": "inside",
    "angle_missing_part(known,n,whole) | compare_difference(a,b)#2": "inside",
    "angle_missing_part(known,n,whole) | quotient(a,b)": "inside",
    "angle_missing_part(known,n,whole) | take_away_many(x,ys)": "inside",
    "answer_check(claim,expr) | measure_compare(a,b)": "inside",
    "answer_check(claim,expr) | product(a,b,known)": "inside",
    "blocks_for(cube,n) | quotient(a,b)": "inside",
    "blocks_value(blocks,cube) | product(a,b)": "inside",
    "clock_angle(t) | compare_difference(a,b)#2": "inside",
    "clock_angle(t) | product(a,b)": "inside",
    "clock_angle(t) | quotient(a,b)": "inside",
    "clock_angle_compare(t1,t2) | frac_compare(x,y)": "inside",
    "clock_angle_compare(t1,t2) | frac_difference(x,y)#2": "inside",
    "clock_angle_compare(t1,t2) | sum(a,b)": "inside",
    "clock_angle_compare(t1,t2) | to_mixed(x)": "inside",
    "closer_to(a,b,n) | digit_value(g,n)": "inside",
    "compare_difference(a,b) | product(a,b)": "inside",
    "compare_difference(a,b) | quotient(a,b)": "inside",
    "compare_difference(a,b) | sum(a,b)": "inside",
    "compare_difference(a,b)#2 | difference(a,b)": "inside",
    "convert(q,to,unit) | groups_total(k,x)": "inside",
    "convert(q,to,unit) | product(a,b)": "inside",
    "convert(q,to,unit) | quotient(a,b)": "inside",
    "count_by(k,start,step) | from_expanded(terms)": "inside",
    "count_by(k,start,step) | sum(a,b)": "inside",
    "count_combinations(units,x) | compare_difference(a,b)#2": "inside",
    "count_combinations(units,x) | product(a,b)": "inside",
    "count_combinations(units,x) | sum_many(xs)": "inside",
    "count_multiples_upto(k,n) | full_groups_of_total(size,xs)": "inside",
    "count_multiples_upto(k,n) | quotient(a,b)": "inside",
    "crossing_lines_angles(d) | compare_difference(a,b)#2": "inside",
    "data_min_max(data,which)#2 | measure_compare(a,b)": "inside",
    "data_range(data)#3 | frac_difference(x,y)#2": "inside",
    "data_total(plot) | frac_difference(x,y)#2": "inside",
    "dec_compare(x,y) | product(a,b)": "inside",
    "dec_compare(x,y) | quotient(a,b)": "inside",
    "dec_equal_among(x,xs)#3 | to_decimal(x)": "inside",
    "dec_equal_test(x,y) | product(a,b)": "inside",
    "dec_equal_test(x,y) | quotient(a,b)": "inside",
    "dec_equal_test(x,y)#4 | product(a,b)": "inside",
    "dec_equal_test(x,y)#4 | quotient(a,b)": "inside",
    "dec_model_make(x) | product(a,b)": "inside",
    "dec_model_make(x) | quotient(a,b)": "inside",
    "dec_model_make(x) | to_mixed(x)": "inside",
    "difference(a,b) | digit_value(g,n)": "inside",
    "difference(a,b) | groups_total(k,x)#2": "inside",
    "digit_value(g,n) | product(a,b,known)": "inside",
    "digit_value_ratio(a,b,g) | product(a,b,known)": "inside",
    "divides_test(k,n) | digit_value(g,n)": "inside",
    "divides_test(k,n) | pattern_term_parity(n,terms)": "inside",
    "divides_test(k,n) | quotient(a,b)": "inside",
    "equations_for_relation_among(eqs,relation) | compare_difference(a,b)#2": "inside",
    "equations_for_relation_among(eqs,relation) | sum_many(xs)": "inside",
    "equiv_any(x) | groups_total(k,x)": "inside",
    "equiv_any(x) | product(a,b)": "inside",
    "equiv_many(k,x) | groups_total(k,x)": "inside",
    "equiv_model_among(models,x)#3 | frac_model_read(model)": "inside",
    "equiv_with_denominator(d,x) | divides_test(k,n)": "inside",
    "equiv_with_denominator(d,x) | product(a,b)": "inside",
    "equiv_with_denominator(d,x) | quotient(a,b)": "inside",
    "expr_among_equal(exprs,x)#3 | frac_difference(x,y)#2": "inside",
    "expr_among_equal(exprs,x)#3 | frac_sum(xs)#2": "inside",
    "expr_among_equal(exprs,x)#3 | groups_total(k,x)": "inside",
    "expr_among_equal(exprs,x)#3 | quotient(a,b)": "inside",
    "expr_among_equal(exprs,x)#3 | sum_many(xs)": "inside",
    "expr_among_equal(exprs,x)#3 | to_mixed(x)": "inside",
    "expr_compare(left,right) | compare_difference(a,b)#2": "inside",
    "expr_compare(left,right) | frac_compare(x,y)": "inside",
    "expr_compare(left,right) | frac_difference(x,y)#2": "inside",
    "expr_compare(left,right) | frac_sum(xs)#2": "inside",
    "expr_compare(left,right) | groups_total(k,x)": "inside",
    "expr_compare(left,right) | measure_compare(a,b)": "inside",
    "expr_compare(left,right) | product(a,b)": "inside",
    "expr_compare(left,right) | sum_many(xs)": "inside",
    "expr_compare(left,right) | to_mixed(x)": "inside",
    "expr_compare(left,right)#2 | compare_difference(a,b)#2": "inside",
    "expr_compare(left,right)#2 | frac_compare(x,y)": "inside",
    "expr_compare(left,right)#2 | frac_difference(x,y)#2": "inside",
    "expr_compare(left,right)#2 | frac_difference(x,y)#3": "inside",
    "expr_compare(left,right)#2 | frac_sum(xs)#2": "inside",
    "expr_compare(left,right)#2 | groups_total(k,x)": "inside",
    "expr_compare(left,right)#2 | measure_compare(a,b)": "inside",
    "expr_compare(left,right)#2 | product(a,b)": "inside",
    "expr_compare(left,right)#2 | sum_many(xs)": "inside",
    "expr_compare(left,right)#2 | to_mixed(x)": "inside",
    "expr_compare(left,right)#3 | frac_compare(x,y)": "inside",
    "expr_compare(left,right)#3 | frac_difference(x,y)#2": "inside",
    "expr_compare(left,right)#3 | frac_sum(xs)#2": "inside",
    "expr_compare(left,right)#3 | groups_total(k,x)": "inside",
    "expr_compare(left,right)#3 | product(a,b)": "inside",
    "expr_compare(left,right)#3 | sum_many(xs)": "inside",
    "expr_compare(left,right)#3 | to_mixed(x)": "inside",
    "expr_compare(left,right)#4 | compare_difference(a,b)#2": "inside",
    "expr_compare(left,right)#4 | frac_compare(x,y)": "inside",
    "expr_compare(left,right)#4 | frac_difference(x,y)#2": "inside",
    "expr_compare(left,right)#4 | frac_sum(xs)#2": "inside",
    "expr_compare(left,right)#4 | groups_total(k,x)": "inside",
    "expr_compare(left,right)#4 | measure_compare(a,b)": "inside",
    "expr_compare(left,right)#4 | product(a,b)": "inside",
    "expr_compare(left,right)#4 | sum_many(xs)": "inside",
    "expr_compare(left,right)#4 | to_mixed(x)": "inside",
    "expr_compare(left,right)#6 | groups_total(k,x)": "inside",
    "expr_value(expr) | compare_difference(a,b)#2": "inside",
    "expr_value(expr) | digit_value(g,n)": "inside",
    "expr_value(expr) | full_groups_of_total(size,xs)": "inside",
    "expr_value(expr) | groups_total(k,x)": "inside",
    "expr_value(expr) | product(a,b)": "inside",
    "expr_value(expr) | product(a,b,known)": "inside",
    "expr_value(expr) | quotient(a,b)": "inside",
    "expr_value(expr) | sum_many(xs)": "inside",
    "expr_value(expr) | to_mixed(x)": "inside",
    "factor_of(n) | divides_test(k,n)": "inside",
    "factor_of(n) | quotient(a,b)": "inside",
    "factor_of(n) | units_in(n,u)": "inside",
    "factor_pairs(n) | quotient(a,b)": "inside",
    "frac_as_sum(k,x)#2 | groups_total(k,x)": "inside",
    "frac_as_whole_times(ways,x) | groups_total(k,x)": "inside",
    "frac_between(x,y) | product(a,b)": "inside",
    "frac_compare(x,y) | compare_difference(a,b)#2": "inside",
    "frac_compare(x,y) | frac_sum(xs)#2": "inside",
    "frac_compare(x,y) | measure_compare(a,b)": "inside",
    "frac_compare(x,y) | product(a,b)": "separate",
    "frac_compare(x,y) | quotient(a,b)": "separate",
    "frac_difference(x,y) | groups_total(k,x)": "inside",
    "frac_difference(x,y)#2 | compare_difference(a,b)#2": "inside",
    "frac_difference(x,y)#2 | groups_total(k,x)": "inside",
    "frac_difference(x,y)#2 | product(a,b)": "inside",
    "frac_difference(x,y)#2 | to_mixed(x)": "inside",
    "frac_difference(x,y)#3 | compare_difference(a,b)#2": "inside",
    "frac_difference(x,y)#3 | frac_difference(x,y)#2": "inside",
    "frac_difference(x,y)#3 | groups_total(k,x)": "inside",
    "frac_difference(x,y)#3 | product(a,b)": "inside",
    "frac_difference(x,y)#4 | sum(a,b)": "inside",
    "frac_difference(x,y)#5 | frac_difference(x,y)#2": "inside",
    "frac_difference(x,y)#5 | groups_total(k,x)": "inside",
    "frac_difference(x,y)#5 | product(a,b)": "inside",
    "frac_difference(x,y)#6 | frac_difference(x,y)#2": "inside",
    "frac_difference(x,y)#7 | product(a,b)": "inside",
    "frac_expr_greater(a,b) | frac_sum(xs)#2": "inside",
    "frac_expr_greater(a,b) | groups_total(k,x)": "inside",
    "frac_expr_greater(a,b) | quotient(a,b)": "inside",
    "frac_expr_greater(a,b)#2 | frac_sum(xs)#2": "inside",
    "frac_expr_greater(a,b)#2 | quotient(a,b)": "inside",
    "frac_greatest(xs) | frac_compare(x,y)": "inside",
    "frac_missing_addend(a,s)#2 | frac_difference(x,y)#2": "inside",
    "frac_missing_addend(a,s)#2 | groups_total(k,x)": "inside",
    "frac_missing_addend(a,s)#3 | frac_sum(xs)#2": "inside",
    "frac_missing_addend(a,s)#4 | frac_difference(x,y)#2": "inside",
    "frac_model_make(d,n) | to_mixed(x)": "inside",
    "frac_model_names(model) | frac_model_read(model)": "inside",
    "frac_model_read(model) | groups_total(k,x)": "inside",
    "frac_model_read(model) | to_decimal(x)": "separate",
    "frac_order(xs) | frac_compare(x,y)": "separate",
    "frac_order(xs) | measure_compare(a,b)": "separate",
    "frac_order(xs) | product(a,b)": "inside",
    "frac_order(xs) | sum(a,b)": "inside",
    "frac_sum(xs) | groups_total(k,x)": "inside",
    "frac_sum(xs) | product(a,b)": "inside",
    "frac_sum(xs)#2 | groups_total(k,x)": "inside",
    "frac_sum(xs)#2 | sum_many(xs)": "inside",
    "frac_sum(xs)#3 | frac_difference(x,y)#2": "inside",
    "frac_sum(xs)#3 | groups_total(k,x)": "inside",
    "frac_sum(xs)#3 | sum(a,b)": "inside",
    "frac_vs_benchmark(b,x)#2 | quotient(a,b)": "inside",
    "full_groups_of_total(size,xs) | quotient(a,b)": "inside",
    "full_groups_of_total(size,xs) | sum(a,b)": "inside",
    "greatest_least(which,xs) | product(a,b)": "inside",
    "greatest_least(which,xs) | quotient(a,b)": "inside",
    "groups_total(k,x) | product(a,b)": "inside",
    "groups_total(k,x)#2 | digit_value(g,n)": "inside",
    "groups_total(k,x)#2 | product(a,b)": "inside",
    "groups_total(k,x)#2 | product(a,b,known)": "inside",
    "groups_total(k,x)#2 | sum_many(xs)": "separate",
    "groups_total(k,x)#3 | product(a,b)": "inside",
    "how_many_fit(A,s)#2 | convert(q,to,unit)": "inside",
    "how_many_fit(A,s)#2 | product(a,b)": "inside",
    "make_with_units(units,x) | product(a,b)": "inside",
    "make_with_units(units,x)#3 | product(a,b)": "inside",
    "make_with_units(units,x)#3 | quotient(a,b)": "inside",
    "measure_compare(a,b) | convert(q,to,unit)": "separate",
    "measure_compare(a,b) | digit_value(g,n)": "inside",
    "measure_compare(a,b) | frac_compare(x,y)": "inside",
    "measure_compare(a,b) | product(a,b)": "inside",
    "measure_compare(a,b) | to_mixed(x)": "inside",
    "measure_compare(a,b)#2 | sum_many(xs)": "inside",
    "measure_compare(a,b)#2 | to_mixed(x)": "inside",
    "measure_sum(unit,xs) | groups_total(k,x)": "inside",
    "measure_sum(unit,xs) | to_mixed(x)": "inside",
    "measure_times(a,b) | groups_total(k,x)": "inside",
    "measure_times(a,b) | to_mixed(x)": "inside",
    "missing_addend(a,s) | digit_value(g,n)": "inside",
    "missing_addend(a,s) | groups_total(k,x)#2": "inside",
    "models_sum(models) | groups_total(k,x)": "inside",
    "multiple_of(above,k) | quotient(a,b)": "inside",
    "nl_between_marks(between,line,nearer) | frac_sum(xs)#2": "inside",
    "nl_between_marks(between,line,nearer) | groups_total(k,x)": "inside",
    "nl_between_marks(between,line,nearer) | quotient(a,b)": "inside",
    "nl_between_marks(between,line,nearer)#2 | frac_sum(xs)#2": "inside",
    "nl_between_marks(between,line,nearer)#2 | groups_total(k,x)": "inside",
    "nl_between_marks(between,line,nearer)#2 | quotient(a,b)": "inside",
    "nl_between_marks(between,line,nearer)#2 | to_decimal(x)": "inside",
    "nl_distance_to(b,line)#2 | quotient(a,b)": "inside",
    "nl_distance_to(b,line)#3 | frac_sum(xs)#2": "inside",
    "nl_distance_to(b,line)#3 | to_mixed(x)": "inside",
    "nl_distance_to(b,line)#4 | to_mixed(x)": "inside",
    "nl_label_ticks(line) | groups_total(k,x)": "inside",
    "nl_locate(line,x)#3 | frac_sum(xs)#2": "inside",
    "nl_locate(line,x)#3 | product(a,b)": "inside",
    "nl_locate(line,x)#4 | compare_difference(a,b)#2": "inside",
    "nl_locate(line,x)#5 | groups_total(k,x)": "inside",
    "nl_locate(line,x)#5 | quotient(a,b)": "inside",
    "nl_locate(line,x)#7 | frac_sum(xs)#2": "inside",
    "nl_locate(line,x)#7 | product(a,b)": "inside",
    "nl_names(line) | groups_total(k,x)": "inside",
    "nl_read(line) | groups_total(k,x)": "inside",
    "nl_read(line) | product(a,b)": "inside",
    "nl_read(line) | to_mixed(x)": "inside",
    "nl_read(line)#2 | groups_total(k,x)": "inside",
    "nl_read(line)#2 | product(a,b)": "inside",
    "nl_read(line)#2 | quotient(a,b)": "inside",
    "nl_read(line)#2 | to_mixed(x)": "inside",
    "nl_vs_benchmark(b,line)#2 | to_mixed(x)": "inside",
    "nl_vs_benchmark(b,line)#3 | product(a,b)": "inside",
    "nl_vs_benchmark(b,line)#3 | quotient(a,b)": "inside",
    "nl_vs_benchmark(b,line)#4 | product(a,b)": "inside",
    "packages_needed(k,n) | quotient(a,b)": "inside",
    "pair_meeting(condition,xs)#2 | product(a,b)": "inside",
    "part_plus_times(a,k) | sum(a,b)": "inside",
    "pattern_contains(start,step,v) | quotient(a,b)": "inside",
    "pattern_term(n,start,step) | sum(a,b)": "inside",
    "pattern_term_parity(n,terms) | compare_difference(a,b)#2": "inside",
    "pattern_term_parity(n,terms) | product(a,b)": "inside",
    "pattern_terms(k,start,step) | sum(a,b)": "inside",
    "perimeter_from_attributes(shape) | frac_sum(xs)#2": "inside",
    "perimeter_from_attributes(shape) | sum_many(xs)": "inside",
    "perimeter_from_attributes(shape) | to_mixed(x)": "inside",
    "perimeter_from_attributes(shape,unit) | count_angles(shape)": "inside",
    "perimeter_from_attributes(shape,unit) | frac_difference(x,y)#2": "inside",
    "product(a,b) | digit_value(g,n)": "inside",
    "product(a,b) | groups_total(k,x)#3": "inside",
    "product(a,b) | product(a,b,known)": "inside",
    "product(a,b) | sum_many(xs)": "separate",
    "product(a,b,known) | product(a,b)": "inside",
    "protractor_read(rays)#2 | compare_difference(a,b)#2": "inside",
    "quotient(a,b) | compare_difference(a,b)#2": "separate",
    "quotient(a,b) | digit_value(g,n)": "inside",
    "quotient(a,b) | full_groups_of_total(size,xs)": "separate",
    "quotient(a,b) | groups_total(k,x)#2": "inside",
    "quotient(a,b) | product(a,b)": "inside",
    "quotient(a,b) | quotient_remainder(a,b)": "inside",
    "quotient(a,b) | times_missing_whole(p,x)": "inside",
    "quotient(a,b) | units_in(n,u)": "inside",
    "quotient_remainder(a,b) | compare_difference(a,b)#2": "inside",
    "quotient_remainder(a,b) | digit_value(g,n)": "inside",
    "quotient_remainder(a,b) | full_groups_of_total(size,xs)": "inside",
    "quotient_remainder(a,b) | groups_total(k,x)#2": "inside",
    "quotient_remainder(a,b) | product(a,b)": "inside",
    "quotient_remainder(a,b) | quotient(a,b)": "inside",
    "rect_area_lw(l,w) | sum_many(xs)": "inside",
    "rect_perimeter(l,w) | sum(a,b)": "inside",
    "rect_side_from_area(A,side) | quotient(a,b)": "inside",
    "rect_sides_for_perimeter(P,whole) | compare_difference(a,b)#2": "inside",
    "round(n,u) | digit_value(g,n)": "inside",
    "round(n,u) | from_expanded(terms)": "inside",
    "round(n,u) | groups_total(k,x)#2": "inside",
    "round(n,u) | sum(a,b)": "inside",
    "round_riddle(values) | digit_value(g,n)": "inside",
    "round_riddle(values) | from_expanded(terms)": "inside",
    "shapes_with_attributes(of,shapes) | symmetry_lines(figure)#2": "inside",
    "share_equally(k,t) | digit_value(g,n)": "inside",
    "share_equally(k,t) | groups_total(k,x)#2": "inside",
    "side_from_perimeter_attributes(P,shape)#2 | frac_difference(x,y)#3": "inside",
    "side_from_perimeter_attributes(P,shape)#2 | frac_sum(xs)#2": "inside",
    "side_from_perimeter_attributes(P,shape)#2 | quotient(a,b)": "inside",
    "side_from_perimeter_attributes(P,shape)#4 | frac_difference(x,y)#3": "inside",
    "side_from_perimeter_attributes(P,shape)#4 | frac_sum(xs)#2": "inside",
    "side_from_perimeter_attributes(P,shape)#4 | quotient(a,b)": "inside",
    "side_from_perimeter_attributes(P,shape)#5 | compare_difference(a,b)#2": "inside",
    "side_from_perimeter_attributes(P,shape)#5 | quotient(a,b)": "inside",
    "side_from_perimeter_attributes(P,shape)#5 | sum_many(xs)": "inside",
    "side_from_perimeter_attributes(P,shape)#6 | quotient(a,b)": "inside",
    "square_side_from_perimeter(P) | frac_difference(x,y)#2": "inside",
    "square_side_from_perimeter(P) | quotient(a,b)": "inside",
    "subset_sum(k,sizes,t)#2 | product(a,b)": "inside",
    "sum(a,b) | digit_value(g,n)": "inside",
    "sum(a,b) | groups_total(k,x)#2": "inside",
    "sum_many(xs) | from_expanded(terms)": "inside",
    "sum_many(xs) | sum(a,b)": "inside",
    "sum_then_times(a,b,k) | sum(a,b)": "inside",
    "sum_vs(limit,xs) | groups_total(k,x)": "inside",
    "sum_vs(limit,xs) | product(a,b)": "inside",
    "sum_vs(limit,xs) | quotient(a,b)": "inside",
    "take_away(x,y) | to_mixed(x)": "inside",
    "take_away_many(unit,x,ys) | to_mixed(x)": "inside",
    "take_away_many(x,ys) | compare_difference(a,b)#2": "inside",
    "take_away_many(x,ys) | difference(a,b)": "inside",
    "take_away_many(x,ys) | groups_total(k,x)#2": "inside",
    "take_away_many(x,ys) | sum_many(xs)": "inside",
    "take_away_many(x,ys)#2 | groups_total(k,x)": "inside",
    "take_away_many(x,ys)#2 | product(a,b)": "inside",
    "take_away_many(x,ys)#2 | quotient(a,b)": "inside",
    "tape_compare_parts(given,m,n) | sum(a,b)": "inside",
    "time_before(d,t) | sum(a,b)": "inside",
    "times_as_many(a,k) | product(a,b)": "inside",
    "times_as_many(a,k)#3 | product(a,b)": "inside",
    "times_as_many_find_k(a,b) | quotient(a,b)": "inside",
    "times_as_many_find_k(a,b)#2 | quotient(a,b)": "inside",
    "times_as_many_find_small(b,k) | frac_difference(x,y)#2": "inside",
    "times_as_many_find_small(b,k) | quotient(a,b)": "inside",
    "times_as_many_test(a,b,k) | product(a,b)": "inside",
    "times_missing_whole(p,x) | quotient(a,b)": "inside",
    "to_mixed(x) | groups_total(k,x)": "inside",
    "to_mixed(x) | quotient(a,b)": "inside",
    "to_mixed(x) | units_in(n,u)": "inside",
    "unit_ratio(a,b) | product(a,b)": "inside",
    "units_in(n,u) | quotient(a,b)": "inside",
    "units_value(k,u) | digit_value(g,n)": "inside",
    "units_value(k,u) | product(a,b,known)": "inside",
    "units_value(k,u) | sum_many(xs)": "inside",
    "which_divide(n,sizes) | quotient(a,b)": "inside",
    "whole_times_frac(k,order,x) | product(a,b)": "inside",
}


# ---- steps only one collected problem uses (P "A skill isn't one problem's quirk"; procedure/check.py, Quirk). Each is
# declared taught (where the material teaches it in its own right) or one problem's quirk (what is unusual about the
# problem; such a step is no skill and its lines count for nothing). The verdicts were made by a reader of the material
# that reports only where, so the skill side never sees the sources (CLAUDE.md "Keep out of view").
ONE_PROBLEM = {
    "ang.is_straight": {"taught": "the items of family straight_test"},
    "ang.straight": {"taught": "the items of family angle_equation_straight"},
    "aux:cmp.decide_keep": {"taught": "the items of families dec_closest and closest_left"},
    "aux:cnt.prev": {"taught": "the items of family dec_less_model"},
    "aux:compare_mixed:x[0],y[0]": {"taught": "the items of family between_test"},
    "aux:dist.decide_from_candidate": {"taught": "the items of families dec_closest and closest_left"},
    "aux:eq.write_total": {"taught": "the items of families equation_product, equation_div and equations_mul_div"},
    "aux:fac.one": {"taught": "the items of families factors, factors_story, prime_test and other_rectangle"},
    "aux:fac.recall_pair": {"taught": "the items of families factors, factors_story and other_rectangle"},
    "aux:geo.rect_sides_from": {"taught": "the items of families rect_perimeter_units, area_perimeter and larger_perimeter"},
    "aux:logic.and_not": {"quirk": "multiple_factor_test.0d044295 joins two tests (a multiple, a factor) in one claim and negates the second; no other problem negates a joined condition and the material teaches no such method"},
    "aux:mix.decide_keep": {"taught": "the items of families mixed_add, mixed_add_story, mixed_sub and mixed_sum_test"},
    "aux:mixed_add:w": {"taught": "the items of families mixed_add, mixed_add_story and mixed_sum_test"},
    "aux:mul.square_fact": {"taught": "the items of family larger_perimeter"},
    "aux:rel.area": {"taught": "the items of families rect_area_units and area_perimeter"},
    "aux:rel.area_side": {"taught": "the items of families side_from_area and larger_perimeter"},
    "aux:rel.square_area": {"taught": "the items of family larger_perimeter"},
    "aux:rel.square_perimeter": {"taught": "the items of families larger_perimeter and square_side"},
    "aux:rel.times_as_many": {"taught": "the items of family compare_sum_group, and the material's multiplicative-comparison items"},
    "aux:test.zero": {"taught": "the items of families factor_test, factors, factors_story and prime_test"},
    "card.decide_fits_high=too big": {"taught": "the items of family round_cards"},
    "card.decide_fits_low=too small": {"taught": "the items of family round_cards"},
    "cnt.level": {"taught": "the items of family scale_read"},
    "eq.write_total": {"taught": "the items of families equation_product, equation_div and equations_mul_div"},
    "fac.pick_side": {"taught": "the items of families factors, factors_story and other_rectangle"},
    "fac.recall_pair": {"taught": "the items of families factors, factors_story and other_rectangle"},
    "frac.decide_num_scale_first=scale the second": {"taught": "the items of families frac_compare_test, frac_compare_model, equiv_test and equiv_test_model"},
    "geo.is_square": {"quirk": "only the 6 by 6 routes of other_rectangle.9d84c0cf need it, because that area is a square number; no problem in the material asks for a square to be recognised from its equal length and width"},
    "geo.name_figure": {"taught": "the items of family name_figure"},
    "geo.rect_sides_from": {"taught": "the items of families rect_perimeter_units, area_perimeter and larger_perimeter"},
    "logic.and_not": {"quirk": "multiple_factor_test.0d044295 joins two tests (a multiple, a factor) in one claim and negates the second; no other problem negates a joined condition and the material teaches no such method"},
    "mix.decide_wholes_differ=compare the fractions": {"taught": "the items of family between_test"},
    "mix.decide_wholes_differ=the wholes settle it": {"taught": "the items of family between_test"},
    "mul.square_fact": {"taught": "the items of family larger_perimeter"},
    "pv.tens_count": {"taught": "the items of families regroup_units and expanded"},
    "aux:rel.missing_part": {"taught": "the items of family angle_equation_straight (the relation the reader found taught there, ang.straight's 180 in its place)"},
    "aux:rel.square_side": {"taught": "the items of family square_side (as rel.square_side)"},
    "rel.add_to_make": {"taught": "the items of family to_whole"},
    "rel.square_area": {"taught": "the items of family larger_perimeter"},
    "rel.square_perimeter": {"taught": "the items of families larger_perimeter and square_side"},
    "rel.square_side": {"taught": "the items of family square_side"},
    "rel.times_as_many": {"taught": "the items of family compare_sum_group, and the material's multiplicative-comparison items"},
    "unit.compare": {"taught": "the items of families order_units and order_lengths"},
}
