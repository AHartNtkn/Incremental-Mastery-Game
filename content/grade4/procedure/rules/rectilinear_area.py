"""Grade 4: rectilinear_area's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The figure is given as its sides in order around it, each "20 ft", or
"?" where the figure doesn't give it; every corner is a right angle, so the sides take turns going across and going
up or down; where the sides alone could close into more than one figure, the figure's turns are given too, the
turn at the end of each side in order, "left" or "right" going around. An area is a plain number (the unit given beside the sides fixes its unit). A rectangle piece is
[across, up] (its two lengths, either way round), "?" for a length still to be found. A cut is the list of pieces
the figure is cut into, or {"whole": the rectangle around the figure, "less": the pieces cut out of it}. A step
that only sets up a calculation for later steps produces the list of values those calculations work on: the pieces'
pairs of lengths, each pair multiplied.
"""
import itertools as _it
import re as _re
from fractions import Fraction as _F


def _length(s):
    if s == "?":
        return None
    if isinstance(s, int) and not isinstance(s, bool):
        return _F(s)
    m = _re.fullmatch(r"\s*(\d[\d,]*)(?:\s+\S.*)?", s)
    if not m:
        raise ValueError(f"not a length: {s!r}")
    return _F(int(m[1].replace(",", "")))


def _crosses(e, f):
    """Whether two sides, each across or up, meet anywhere (touching counts)."""
    (a, b), (c, d) = e, f
    ex0, ex1 = sorted((a[0], b[0])); ey0, ey1 = sorted((a[1], b[1]))
    fx0, fx1 = sorted((c[0], d[0])); fy0, fy1 = sorted((c[1], d[1]))
    return ex0 <= fx1 and fx0 <= ex1 and ey0 <= fy1 and fy0 <= ey1


def _turns_of(pts):
    n = len(pts)
    out = []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        out.append("left" if (bx - ax) * (cy - by) - (by - ay) * (cx - bx) > 0 else "right")
    return out


def _figures(sides, turns=None):
    """Every figure the sides can make (with the turns, where given): the corners in order, for each way of turning
    at the corners that closes the figure without it crossing itself, with the one length not given (if any) worked
    out. Figures that are mirror images of each other are the same figure."""
    if turns is not None:
        if len(turns) != len(sides) or set(turns) - {"left", "right"}:
            raise ValueError("not a turn at the end of each side")
        flipped = ["right" if t == "left" else "left" for t in turns]
        return [f for f in _figures(sides) if _turns_of(f) in (list(turns), flipped)]
    ls = [_length(s) for s in sides]
    n = len(ls)
    unknown = [i for i, x in enumerate(ls) if x is None]
    if n < 4 or n % 2 or len(unknown) > 1:
        raise ValueError("not a figure with right-angle corners and at most one side not given")
    out = []
    for signs in _it.product((1, -1), repeat=n - 1):
        sg = (1,) + signs
        vals = list(ls)
        if unknown:
            u = unknown[0]
            rest = sum(sg[i] * vals[i] for i in range(u % 2, n, 2) if i != u)
            x = -rest / sg[u]
            if x <= 0:
                continue
            vals[u] = x
        if sum(sg[i] * vals[i] for i in range(0, n, 2)) or sum(sg[i] * vals[i] for i in range(1, n, 2)):
            continue
        pts = [(_F(0), _F(0))]
        for i in range(n - 1):
            x, y = pts[-1]
            pts.append((x + sg[i] * vals[i], y) if i % 2 == 0 else (x, y + sg[i] * vals[i]))
        edges = [(pts[i], pts[(i + 1) % n]) for i in range(n)]
        if any(_crosses(edges[i], edges[j]) for i in range(n) for j in range(i + 2, n)
               if not (i == 0 and j == n - 1)):
            continue
        out.append(pts)
    if not out:
        raise ValueError("these sides make no figure")
    return out


def _area_of(pts):
    n = len(pts)
    return abs(sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))) / 2


def _area(sides, unit=None, turns=None):
    areas = {_area_of(p) for p in _figures(sides, turns)}
    if len(areas) != 1:
        raise ValueError("the sides don't fix the area")
    a = areas.pop()
    return int(a) if a.denominator == 1 else f"{a.numerator}/{a.denominator}"


def _strips(pts, axis):
    """The figure cut along every line through its corners across (axis 1: strips one above another) or up
    (axis 0): for each strip, its two edges and the stretches of it inside the figure."""
    n = len(pts)
    cuts = sorted({p[axis] for p in pts})
    other = 1 - axis
    walls = [(pts[i], pts[(i + 1) % n]) for i in range(n) if pts[i][other] == pts[(i + 1) % n][other]]
    out = []
    for lo, hi in zip(cuts, cuts[1:]):
        mid = (lo + hi) / 2
        xs = sorted(a[other] for a, b in walls if min(a[axis], b[axis]) < mid < max(a[axis], b[axis]))
        out.append((lo, hi, [(xs[i], xs[i + 1]) for i in range(0, len(xs), 2)]))
    return out


def _pieces(strips, axis, merge):
    """Rectangles [across, up] from strips; with merge, one stretch running on unchanged through neighbouring
    strips is one rectangle."""
    runs = []  # [start, end, stretch]
    for lo, hi, stretches in strips:
        for s in stretches:
            for r in runs:
                if merge and r[1] == lo and r[2] == s:
                    r[1] = hi
                    break
            else:
                runs.append([lo, hi, s])
    out = []
    for lo, hi, (a, b) in runs:
        out.append((b - a, hi - lo) if axis == 1 else (hi - lo, b - a))
    return out


def _outside(strips, lo_o, hi_o):
    """The same strips with each stretch replaced by the stretches of the surrounding rectangle outside the figure."""
    out = []
    for lo, hi, stretches in strips:
        gaps, at = [], lo_o
        for a, b in stretches:
            if a > at:
                gaps.append((at, a))
            at = b
        if at < hi_o:
            gaps.append((at, hi_o))
        out.append((lo, hi, gaps))
    return out


def _cuts(pts):
    """Every cut the rule allows: (pieces) for a cut into rectangles, or (whole, pieces taken out)."""
    lists, takes = [], []
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    whole = (max(xs) - min(xs), max(ys) - min(ys))
    for axis in (0, 1):
        st = _strips(pts, axis)
        other = 1 - axis
        lo_o = min(p[other] for p in pts); hi_o = max(p[other] for p in pts)
        out = _outside(st, lo_o, hi_o)
        for merge in (False, True):
            lists.append(_pieces(st, axis, merge))
            gaps = _pieces(out, axis, merge)
            if gaps:
                takes.append((whole, gaps))
    return lists, takes


def _fits(piece, real):
    if not (isinstance(piece, list) and len(piece) == 2):
        return False
    vals = [None if v == "?" else _length(v) for v in piece]
    return any(all(v is None or v == r for v, r in zip(vals, order)) for order in (real, real[::-1]))


def _match(pieces, reals):
    """Whether the stated pieces are the real ones, one for one, in any order."""
    if not isinstance(pieces, list) or len(pieces) != len(reals):
        return False

    def go(i, left):
        if i == len(pieces):
            return True
        return any(_fits(pieces[i], left[j]) and go(i + 1, left[:j] + left[j + 1:]) for j in range(len(left)))

    return go(0, list(reals))


def _cut_ok(result, sides, turns=None):
    for pts in _figures(sides, turns):
        lists, takes = _cuts(pts)
        if isinstance(result, dict):
            if set(result) != {"whole", "less"}:
                return False
            if any(_fits(result["whole"], w) and _match(result["less"], g) for w, g in takes):
                return True
        elif any(_match(result, ps) for ps in lists):
            return True
    return False


def _fill(pieces, fill):
    """The pieces with each "?" replaced, in order, by the lengths found for them: the pairs to multiply."""
    fill = list(fill)

    def done(p):
        out = []
        for v in p:
            out.append(fill.pop(0) if v == "?" else int(_length(v)))
        return out

    if isinstance(pieces, dict):
        res = {"whole": done(pieces["whole"]), "less": [done(p) for p in pieces["less"]]}
    else:
        res = [done(p) for p in pieces]
    if fill:
        raise ValueError("more lengths than pieces still to find")
    return res


def _pairs_same(v):
    def key(ps):
        return sorted(sorted(p) for p in ps)
    return {"whole": sorted(v["whole"]), "less": key(v["less"])} if isinstance(v, dict) else key(v)


RULES = {
    "rectilinear_area": {
        "result": {
            "words": "the figure's area: the sum of the areas of rectangles it is cut into, or the area of the "
                     "rectangle around it less the rectangles cut out of that, each rectangle's area its two "
                     "lengths multiplied",
            "run": _area,
        },
        "cut": {
            "words": "a way to see the figure as rectangles: cut it along lines through its corners, all across or "
                     "all up and down, into rectangles, or see it as the rectangle around it with rectangles cut out; "
                     "each rectangle's two lengths, where the figure gives them, '?' where they are still to be found",
            "check": _cut_ok,
        },
        "rest": {
            "words": "a length on one side of the figure and the known part of it: the rest of it, the length less "
                     "the known part",
            "run": lambda whole, part: whole - part,
        },
        "setup": {
            "words": "the cut, and the lengths found for its '?'s in order: each rectangle's two lengths, the pairs "
                     "to multiply (to add up, or for a rectangle around the figure, the first less the others)",
            "run": _fill,
            "same": _pairs_same,
        },
    },
}
