"""Grade 4: side_from_perimeter_attributes's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A shape is given the way the problems give it: "polygon", its corners
in order, side i running from corner i to corner i + 1; "labels", side i's length by i ("?" for an unknown side); and
its lines of symmetry as "line", "lines", or only their number, "symmetry_lines". A drawing is not to scale and its
corners are drawn only nearly where they belong, so each side is matched with the side nearest where a line of
symmetry puts it, never by drawn lengths; where only the number of lines is given, the lines are those that put
every corner within a small part of the shape's size of a corner. Sides that are equal are written as groups of
side numbers, [["2", "3"]]; a side's length found from its mirror side as {side: length}.
"""
import math as _m
from fractions import Fraction as _F

_TOL = 0.03  # how near, as a part of the shape's size, a drawn corner must be to where a mirror puts it


def _num(q):
    q = _F(q).limit_denominator(1000)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _pts(shape):
    return [tuple(map(float, p)) for p in shape["polygon"]]


def _size(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return max(max(xs) - min(xs), max(ys) - min(ys))


def _reflect(p, line):
    (x1, y1), (x2, y2) = line
    dx, dy = x2 - x1, y2 - y1
    t = ((p[0] - x1) * dx + (p[1] - y1) * dy) / (dx * dx + dy * dy)
    fx, fy = x1 + t * dx, y1 + t * dy
    return 2 * fx - p[0], 2 * fy - p[1]


def _side_map(pts, line, tol=None):
    """{side: its mirror side}: the side nearest where the line puts it. With tol, None unless every side lands
    within tol of its mirror side (so the line maps the polygon onto itself)."""
    n, out = len(pts), {}
    for i in range(n):
        a, b = _reflect(pts[i], line), _reflect(pts[(i + 1) % n], line)
        miss, j = min((min(max(_m.dist(a, pts[j]), _m.dist(b, pts[(j + 1) % n])),
                           max(_m.dist(a, pts[(j + 1) % n]), _m.dist(b, pts[j]))), j) for j in range(n))
        if tol is not None and miss > tol:
            return None
        out[i] = j
    return out


def _own_lines(pts, tol):
    """The polygon's lines of symmetry: each passes through its centre and a corner or a side's middle."""
    n = len(pts)
    cx, cy = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    marks = pts + [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    lines, dirs = [], []
    for q in marks:
        if _m.dist(q, (cx, cy)) < 1e-9:
            continue
        ang = _m.atan2(q[1] - cy, q[0] - cx) % _m.pi
        if any(abs(ang - a) < 0.05 or abs(abs(ang - a) - _m.pi) < 0.05 for a in dirs):
            continue
        line = [(cx, cy), q]
        if _side_map(pts, line, tol) is not None:
            lines.append(line)
            dirs.append(ang)
    return lines


def _lines(shape, pts, tol):
    if shape.get("line"):
        return [shape["line"]]
    if shape.get("lines"):
        return list(shape["lines"])
    if shape.get("symmetry_lines"):
        found = _own_lines(pts, tol)
        if len(found) != shape["symmetry_lines"]:
            raise ValueError("the drawing doesn't show that many lines of symmetry")
        return found
    return []


def _groups(shape):
    """Every group of sides the lines of symmetry make equal, as sorted lists of side numbers (groups of one left
    out)."""
    pts = _pts(shape)
    tol = _TOL * _size(pts)
    parent = list(range(len(pts)))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for line in _lines(shape, pts, tol):
        mp = _side_map(pts, [tuple(map(float, p)) for p in line])
        if sorted(mp.values()) != list(range(len(pts))):
            raise ValueError("a line that isn't a line of symmetry")
        for i, j in mp.items():
            parent[find(i)] = find(j)
    out = {}
    for i in range(len(pts)):
        out.setdefault(find(i), []).append(i)
    return [[str(i) for i in g] for g in out.values() if len(g) > 1]


def _known(shape):
    return {str(k): v for k, v in (shape.get("labels") or {}).items() if v != "?"}


def _mirror_lengths(shape):
    known = _known(shape)
    out = {}
    for g in _groups(shape):
        given = {known[s] for s in g if s in known}
        if len(given) > 1:
            raise ValueError("equal sides given different lengths")
        if given:
            out.update({s: next(iter(given)) for s in g if s not in known})
    return out


def _lengths(P, shape):
    """The length of each side not given, in side order."""
    n = len(shape["polygon"])
    known = _known(shape)
    length = dict(known)
    length.update(_mirror_lengths(shape))
    groups = {s: g for g in _groups(shape) for s in g}
    unknown = [str(i) for i in range(n) if str(i) not in length]
    if unknown:
        group = groups.get(unknown[0], [unknown[0]])
        if set(unknown) != set(group):
            raise ValueError("more than one unknown length")
        each = (_F(str(P)) - sum(_F(str(v)) for v in length.values())) / len(group)
        if each <= 0:
            raise ValueError("no such shape")
        length.update({s: _num(each) for s in group})
    return [length[str(i)] for i in range(n) if str(i) not in known]


def _flat(v):
    if isinstance(v, dict):
        return [x for y in v.values() for x in _flat(y)]
    if isinstance(v, list):
        return [x for y in v for x in _flat(y)]
    return [v]


def _same_lengths(v):
    return sorted({str(_F(str(x))) for x in _flat(v)}, key=lambda s: _F(s))


def _equal_check(result, shape):
    """Each group named is a group of two or more sides that the lines of symmetry make equal, or part of one."""
    truth = [set(g) for g in _groups(shape)]
    return (isinstance(result, list) and bool(result)
            and all(isinstance(g, list) and len(set(g)) >= 2 and any(set(g) <= t for t in truth) for g in result))


def _join(a, b):
    groups = [set(g) for g in a + b]
    merged = True
    while merged:
        merged = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                if groups[i] & groups[j]:
                    groups[i] |= groups.pop(j)
                    merged = True
                    break
            if merged:
                break
    return [sorted(g, key=int) for g in groups]


def _same_groups(v):
    return sorted(sorted(g, key=int) for g in v)


RULES = {
    "side_from_perimeter_attributes": {
        "result": {
            "words": "the length of every side not given: sides that a line of symmetry matches are equal, so each "
                     "takes the length of a given side it is matched with; the sides still unknown, all equal, share "
                     "what the perimeter has left after the known sides equally",
            "run": _lengths,
            "same": _same_lengths,
        },
        "equal_sides": {
            "words": "sides a line of symmetry matches with each other, as groups of sides that are equal: each line "
                     "puts every side onto its mirror side",
            "check": _equal_check,
            "same": _same_groups,
        },
        "mirror_length": {
            "words": "the length of each side not given that a line of symmetry matches with a side whose length is "
                     "given: that given length",
            "run": _mirror_lengths,
        },
        "join": {
            "words": "two findings of equal sides put together: groups that share a side are one group",
            "run": _join,
            "same": _same_groups,
        },
    },
}
