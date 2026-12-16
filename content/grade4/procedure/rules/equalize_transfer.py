"""Grade 4: equalize_transfer's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written as the problems write it, a count of each unit
it is made of ("7 dollars 32 cents", "2 dollars"), or as money is written ("$2.64", "64¢"); amounts are equal when
they come to the same quantity, however written.
"""
import re as _re

_FAMILIES = [
    {"cent": 1, "dollar": 100},
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"mg": 1, "g": 1000, "kg": 1000000},
    {"oz": 1, "lb": 16, "ton": 32000},
    {"mL": 1, "L": 1000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
]
_NAMES = {
    "¢": "cent", "millimeter": "mm", "centimeter": "cm", "meter": "m", "kilometer": "km", "inch": "in",
    "inches": "in", "foot": "ft", "feet": "ft", "yard": "yd", "mile": "mi", "milligram": "mg", "gram": "g",
    "kilogram": "kg", "ounce": "oz", "pound": "lb", "milliliter": "mL", "liter": "L", "cup": "c", "pint": "pt",
    "quart": "qt", "gallon": "gal", "second": "s", "minute": "min", "hour": "h", "hr": "h",
}


def _unit(u):
    """(family, size in the family's smallest unit) of a unit as written."""
    for name in (u, u[:-1] if u.endswith("s") else None):
        if name is None:
            continue
        name = _NAMES.get(name, name)
        for i, fam in enumerate(_FAMILIES):
            if name in fam:
                return i, fam[name]
    raise ValueError(f"unknown unit {u!r}")


def _parts(a):
    """[(count, unit as written)] of an amount."""
    s = str(a).strip()
    m = _re.fullmatch(r"\$([\d,]+)(?:\.(\d\d))?", s)
    if m:
        return [(int(m[1].replace(",", "")), "dollars")] + ([(int(m[2]), "cents")] if m[2] else [])
    out = []
    for n, u in _re.findall(r"([\d,]+)\s*(¢|[A-Za-z][A-Za-z]*(?: oz)?)", s):
        out.append((int(n.replace(",", "")), u))
    if not out or _re.sub(r"([\d,]+)\s*(¢|[A-Za-z][A-Za-z]*(?: oz)?)", "", s).strip():
        raise ValueError(f"not an amount: {a!r}")
    return out


def _qty(a):
    """(family, quantity in the family's smallest unit) of an amount."""
    fams, total = set(), 0
    for n, u in _parts(a):
        f, size = _unit(u)
        fams.add(f)
        total += n * size
    if len(fams) != 1:
        raise ValueError(f"{a!r} mixes kinds of units")
    return fams.pop(), total


def _write(q, units):
    """A quantity written as counts of the given units (as written), largest first, leaving out a zero count."""
    units = sorted(set(units), key=lambda u: -_unit(u)[1])
    out, left = [], q
    for u in units:
        size = _unit(u)[1]
        n, left = divmod(left, size)
        if n:
            out.append(f"{n} {u[:-1] if n == 1 and u.endswith('s') and u != 's' else u}")
    if left:
        raise ValueError(f"{q} doesn't come out in {units}")
    return " ".join(out) or f"0 {units[-1]}"


def _units_of(*amounts):
    """The units the amounts are written with, as written ("¢" as "cents")."""
    return ["cents" if u == "¢" else u for a in amounts for _, u in _parts(a)]


def _same(v):
    return list(_qty(v))


def _result(a, b):
    (fa, qa), (fb, qb) = _qty(a), _qty(b)
    if fa != fb or qa <= qb or (qa - qb) % 2:
        raise ValueError("not two amounts of one kind, a greater, whose difference halves in the units given")
    return _write((qa - qb) // 2, _units_of(a, b))


def _largest(a, b, sign):
    """The counts of the larger unit the two amounts are written with, added (sign 1) or subtracted (sign -1)."""
    pa, pb = _parts(a), _parts(b)
    (na, ua), (nb, ub) = pa[0], pb[0]
    if _unit(ua) != _unit(ub) or len(pa) < 2 or len(pb) < 2:
        raise ValueError("not two amounts written in the same two units")
    return _write((na + sign * nb) * _unit(ua)[1], [ua])


def _to_large(q, unit):
    f, n = _qty(q)
    if _unit(unit)[0] != f:
        raise ValueError(f"{unit} doesn't measure {q}")
    return _write(n, _units_of(q) + [unit])


def _jump(reached, target):
    (f1, q1), (f2, q2) = _qty(reached), _qty(target)
    if f1 != f2 or q2 < q1:
        raise ValueError("the target is not past the amount reached")
    return _write(q2 - q1, _units_of(reached, target))


def _add(jumps):
    qs = [_qty(j) for j in jumps]
    if len({f for f, _ in qs}) != 1:
        raise ValueError("jumps of different kinds")
    return _write(sum(q for _, q in qs), _units_of(*jumps))


RULES = {
    "equalize_transfer": {
        "result": {
            "words": "half of the amount by which a is greater than b: after a passes that much to b, the two are "
                     "equal",
            "run": _result,
            "same": _same,
        },
        "large_sum": {
            "words": "the counts of the larger unit in the two amounts, added, as an amount of that unit",
            "run": lambda a, b: _largest(a, b, 1),
            "same": _same,
        },
        "large_difference": {
            "words": "the count of the larger unit in b taken from that in a, as an amount of that unit",
            "run": lambda a, b: _largest(a, b, -1),
            "same": _same,
        },
        "to_large": {
            "words": "an amount of the smaller unit written as a count of the larger unit and a count of the smaller "
                     "unit, the smaller count less than one of the larger",
            "run": _to_large,
            "same": _same,
        },
        "jump": {
            "words": "counting up from the amount reached to the target: how much is added to get there",
            "run": _jump,
            "same": _same,
        },
        "add_jumps": {
            "words": "the jumps counted up, added: the whole distance counted up",
            "run": _add,
            "same": _same,
        },
    },
}
