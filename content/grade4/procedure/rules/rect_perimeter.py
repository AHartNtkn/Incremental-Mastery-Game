"""Grade 4: rect_perimeter's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A length is written as the givens write it: a plain number where the
problem fixes its unit, else with its unit ("75 cm", "46 ft 11 in"). A step that sets up a calculation gives the
values that calculation works on: 2 × (l + w) is [2, [l, w]].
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


def _perimeter(l, w):
    """The perimeter, as a count of the smallest unit the sides name, and that unit."""
    (a, b), unit = _counts(l, w)
    return 2 * (a + b), unit


def _result_check(result, l, w):
    """The perimeter. A plain number is a count of the smallest unit the sides name; an amount written with units
    is in one unit, or in two with the smaller part less than one of the larger; a list [a, b] is a count of the
    larger and of the smaller unit the sides name."""
    total, small = _perimeter(l, w)
    if small is None:
        return not isinstance(result, (list, bool)) and _num(result) == total
    kind, size, _ = _unit(small)
    total *= size
    if isinstance(result, list):
        big = max((u for x in (l, w) for _, u in _parts(x)), key=lambda u: _unit(u)[1])
        r = _unit(big)[1] // size
        if len(result) != 2 or big == small or not 0 <= _num(result[1]) < r:
            return False
        return _num(result[0]) * _unit(big)[1] + _num(result[1]) * size == total
    got = _parts(result)
    if len(got) == 1 and got[0][1] is None:
        return got[0][0] * size == total
    units = [_unit(u) for _, u in got]
    if len(got) > 2 or any(k != kind for k, _, _ in units) or len({n for _, _, n in units}) != len(units):
        return False
    if len(got) == 2 and not (units[0][1] > units[1][1] and got[1][0] * units[1][1] < units[0][1]):
        return False
    return sum(n * s for (n, _), (_, s, _) in zip(got, units)) == total


def _formula(l, w):
    return [2, [l, w]]


def _same_formula(v):
    two = [x for x in v if not isinstance(x, list)]
    pair = [x for x in v if isinstance(x, list)]
    if len(v) != 2 or len(two) != 1 or len(pair) != 1 or _num(two[0]) != 2 or len(pair[0]) != 2:
        raise ValueError(v)
    return [2, _bag(_drop(x) for x in pair[0])]


def _same_doubles(v):
    out = []
    for p in v:
        if len(p) != 2:
            raise ValueError(v)
        a, b = p
        out.append(_drop(b) if not isinstance(a, list) and _num(a) == 2 else _drop(a))
    return _bag(out)


def _half(l, w):
    (a, b), _ = _counts(l, w)
    return _int(a + b)


def _add_larger(larger, mixed):
    return [_int(_num(larger) + _num(mixed[0])), _int(_num(mixed[1]))]


RULES = {
    "rect_perimeter": {
        "result": {
            "words": "the distance around the rectangle: twice the length and twice the width, added; with the sides "
                     "in different units, in the smallest unit they name, or in two units with the smaller part less "
                     "than one of the larger",
            "check": _result_check,
        },
        "formula": {
            "words": "twice the sum of the length and the width, set up: [2, [the length, the width]]",
            "run": _formula,
            "same": _same_formula,
        },
        "doubles": {
            "words": "twice the length and twice the width, set up to be added: [[2, the length], [2, the width]]",
            "run": lambda l, w: [[2, l], [2, w]],
            "same": _same_doubles,
        },
        "sides": {
            "words": "the four sides, set up to be added: the length and the width, each twice",
            "run": lambda l, w: [l, w, l, w],
            "same": lambda v: _bag(_drop(x) for x in v),
        },
        "half": {
            "words": "one length and one width, half the way around: the length and the width added",
            "run": _half,
        },
        "double": {
            "words": "half the way around, doubled, set up: [2, half the way around]",
            "run": lambda half: [2, half],
            "same": lambda v: _bag(_drop(x) for x in v),
        },
        "add_larger": {
            "words": "a count of the larger unit added to an amount written as [count of the larger unit, count of "
                     "the smaller unit]: [the two counts of the larger unit added, the count of the smaller unit]",
            "run": _add_larger,
        },
    },
}
