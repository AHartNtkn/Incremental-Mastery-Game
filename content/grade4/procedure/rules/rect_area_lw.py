"""Grade 4: rect_area_lw's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A length is written as the givens write it: a plain number where the
problem fixes its unit, else with its unit ("11 ft", "5 ft 8 in"). An area is a plain number, a count of the square
of the smallest unit the sides name. A step that sets up a product gives the two numbers to multiply.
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


def _area(l, w):
    (a, b), _ = _counts(l, w)
    return _int(a * b)


RULES = {
    "rect_area_lw": {
        "result": {
            "words": "the number of unit squares that cover the rectangle: the length times the width, both counted "
                     "in the smallest unit the sides name, giving the area in that unit's squares",
            "run": _area,
        },
        "factors": {
            "words": "the area as a product, set up: the length and the width, the two numbers to multiply, in either "
                     "order (each a count of the unit the problem fixes)",
            "run": lambda l, w: [l, w],
            "same": lambda v: _bag(_drop(x) for x in v),
        },
        "add_row": {
            "words": "the squares counted so far, row by row, and one row more: the count so far and the squares in "
                     "one row, added",
            "run": lambda total, row: _int(_num(total) + _num(row)),
        },
    },
}
