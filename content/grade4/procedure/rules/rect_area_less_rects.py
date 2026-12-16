"""Grade 4: rect_area_less_rects's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A length is written as the givens write it: a plain number where the
problem fixes its unit, else with its unit ("26 cm"); a rectangle is [length, width]. An area is a plain number, a
count of the square of the smallest unit the sides name. A step that sets up a calculation gives the values it works
on: a product is its two numbers [a, b], a sum of products the list of their pairs.
"""
import json as _json
import re as _re
from fractions import Fraction as _F

# ---- lengths written as the givens write them: 12, "1,000", "11 ft", "5 ft 8 in" ----
_LENGTHS = [
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
]
_NAMES = {
    "millimeter": "mm", "centimeter": "cm", "meter": "m", "metre": "m", "kilometer": "km", "inch": "in",
    "inches": "in", "foot": "ft", "feet": "ft", "yard": "yd", "mile": "mi",
}
_NUMBER = _re.compile(r"\d[\d,]*(?: \d+/\d+)?|\d+/\d+")


def _unit(u):
    """(kind, size in the smallest unit of its kind, usual name) of a length unit."""
    u = u.strip()
    for name in (u, u[:-1] if u.endswith("s") and len(u) > 2 else None):
        if name is None:
            continue
        name = _NAMES.get(name, name)
        for i, kind in enumerate(_LENGTHS):
            if name in kind:
                return i, kind[name], name
    raise ValueError(f"unknown unit {u!r}")


def _num(s):
    """An exact number from 12, "1,000", "3/4" or "1 1/3"."""
    if isinstance(s, bool):
        raise ValueError(s)
    if isinstance(s, int):
        return _F(s)
    s = s.strip().replace(",", "")
    if " " in s:
        w, f = s.split(" ")
        return int(w) + _F(f)
    return _F(s)


def _parts(x):
    """A length as [(count, unit or None)], in the order written."""
    if isinstance(x, (int, bool)):
        return [(_num(x), None)]
    if not isinstance(x, str):
        raise ValueError(x)
    s, out = x.strip(), []
    while s:
        m = _NUMBER.match(s)
        if not m:
            raise ValueError(x)
        n, s = _num(m[0]), s[m.end():].strip()
        u = _re.match(r"[A-Za-z]+", s)
        if u:
            out.append((n, _unit(u[0])[2]))
            s = s[u.end():].strip()
        else:
            out.append((n, None))
    if not out or (len(out) > 1 and any(u is None for _, u in out)):
        raise ValueError(x)
    return out


def _counts(*xs):
    """The lengths xs as whole counts of the smallest unit any of them names (plain numbers where none names one),
    and that unit."""
    ps = [_parts(x) for x in xs]
    units = {u for p in ps for _, u in p if u}
    if not units:
        return [p[0][0] for p in ps], None
    if any(u is None for p in ps for _, u in p):
        raise ValueError("a length with a unit and one without")
    kinds = {_unit(u)[0] for u in units}
    if len(kinds) != 1:
        raise ValueError("lengths of different kinds")
    small = min(units, key=lambda u: _unit(u)[1])
    size = _unit(small)[1]
    out = [sum(n * _unit(u)[1] for n, u in p) / size for p in ps]
    return out, small


def _int(q):
    q = _F(q)
    if q.denominator != 1:
        raise ValueError(q)
    return int(q)


def _drop(x):
    """A length with the unit its role fixes left out, so that 11, "11" and "11 ft" are one, and "5 ft 10 in" and
    [5, 10] are one."""
    if isinstance(x, list):
        return [str(_num(i)) if not isinstance(i, list) else _drop(i) for i in x]
    p = _parts(x)
    return str(p[0][0]) if len(p) == 1 else [str(n) for n, _ in p]


def _key(v):
    return _json.dumps(v, sort_keys=True)


def _bag(xs):
    """Items in any order."""
    return sorted(xs, key=_key)


def _tiles(whole, pieces):
    """Whether the rectangles `pieces` ([a, b] each, turned either way) fit together, without overlapping, to fill
    the rectangle `whole` exactly."""
    W, H = (_int(s) for s in whole)
    ps = [tuple(_int(s) for s in p) for p in pieces]
    if W <= 0 or H <= 0 or any(a <= 0 or b <= 0 for a, b in ps) or sum(a * b for a, b in ps) != W * H:
        return False
    tops = [0] * W  # how far down each column is filled; pieces go in the highest, then leftmost, gap

    def place(left):
        if not left:
            return True
        y = min(tops)
        x = tops.index(y)
        run = 0
        while x + run < W and tops[x + run] == y:
            run += 1
        tried = set()
        for i, (a, b) in enumerate(left):
            for w, h in {(a, b), (b, a)}:
                if (w, h) in tried or w > run or y + h > H:
                    continue
                tried.add((w, h))
                for c in range(x, x + w):
                    tops[c] += h
                if place(left[:i] + left[i + 1:]):
                    return True
                for c in range(x, x + w):
                    tops[c] -= h
        return False

    return place(ps)


def _side(s, cut=False):
    """A side written as a length, or (cut False) the list of lengths laid end to end that make it, or (cut True)
    [a length, the part of it taken off]."""
    if isinstance(s, list):
        return s[0] - s[1] if cut else sum(s)
    return s


def _num_all(s):
    return [_num(x) for x in s] if isinstance(s, list) else _num(s)


def _sides(l, w, cuts):
    """The whole's sides and each cut's, all as counts of the smallest unit any of them names."""
    s, _ = _counts(l, w, *(x for c in cuts for x in c))
    return s[:2], [s[i:i + 2] for i in range(2, len(s), 2)]


def _left(l, w, cuts):
    (a, b), pieces = _sides(l, w, cuts)
    return _int(a * b - sum(x * y for x, y in pieces))


def _pack_check(result, cuts):
    """result {"whole": [side, side], "gap": [side, side]}: the cut rectangles, put together without overlapping,
    fill the whole except for a rectangular gap."""
    if set(result) != {"whole", "gap"}:
        return False
    s, _ = _counts(*(x for c in cuts for x in c))
    pieces = [s[i:i + 2] for i in range(0, len(s), 2)]
    whole = [_side(_num_all(x)) for x in result["whole"]]
    gap = [_side(_num_all(x), cut=True) for x in result["gap"]]
    return len(whole) == 2 and len(gap) == 2 and _tiles(whole, pieces + [gap])


def _split_check(result, l, w, cuts):
    """result [[side, side], ...]: rectangles that, with the cut ones, fill the whole without overlapping. A side is
    a length or [a length, the part of it taken off]."""
    whole, pieces = _sides(l, w, cuts)
    rest = [[_side(_num_all(x), cut=True) for x in r] for r in result]
    return all(len(r) == 2 for r in rest) and _tiles(whole, pieces + rest)


def _same_part(p):
    """An area (a number), a rectangle's two sides (the numbers to multiply), or a list of areas to add."""
    return _bag(_drop(x) for x in p) if isinstance(p, list) else _drop(p)


RULES = {
    "rect_area_less_rects": {
        "result": {
            "words": "the area of the rectangle less the areas of the rectangles inside it, each area its length "
                     "times its width; with sides in different units, all counted in the smallest unit they name, "
                     "giving the area in that unit's squares",
            "run": _left,
        },
        "factors": {
            "words": "one rectangle's area as a product, set up: its length and its width, the two numbers to "
                     "multiply, in either order (each a count of the unit the problem fixes)",
            "run": lambda l, w: [l, w],
            "same": lambda v: _bag(_drop(x) for x in v),
        },
        "less": {
            "words": "an area found by taking one away from another, set up: [the whole, what is taken from it], each "
                     "an area, or a rectangle's two sides to multiply, or a list of areas to add",
            "run": lambda whole, cut: [whole, cut],
            "same": lambda v: [_same_part(p) for p in v],
        },
        "add": {
            "words": "an area as a sum of rectangles' areas, set up: each rectangle's [length, width], the products to "
                     "add",
            "run": lambda pieces: [list(p) for p in pieces],
            "same": lambda v: _bag(_bag(_drop(x) for x in p) for p in v),
        },
        "pack": {
            "words": "the rectangles inside put together so that they fill a larger rectangle (a block) but for a "
                     "rectangular gap: {\"whole\": the block's two sides, \"gap\": the gap's two sides}, each side a "
                     "length, or for the block the lengths laid end to end that make it, or for the gap [a length, "
                     "the part of it the rectangles cover]",
            "check": _pack_check,
        },
        "split_rest": {
            "words": "the part of the rectangle the ones inside leave uncovered, cut into rectangles: each [side, "
                     "side], a side being a length or [a length, the part of it taken off]",
            "check": _split_check,
        },
    },
}
