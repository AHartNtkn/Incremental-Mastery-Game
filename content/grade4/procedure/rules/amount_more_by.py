"""Grade 4: amount_more_by's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written as text, a count and a unit for each unit it
uses, largest unit first ("2 min 23 s"); counts may carry thousands commas.
"""
import re as _re

# Each unit as a count of its kind's smallest unit; units of one kind convert into each other.
_KINDS = [
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"g": 1, "kg": 1000},
    {"oz": 1, "lb": 16},
    {"mL": 1, "L": 1000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
]
_UNIT = {u: (i, v) for i, k in enumerate(_KINDS) for u, v in k.items()}


def _parts(amount):
    """[(count, unit)] of an amount as written."""
    toks = _re.findall(r"(\d[\d,]*)\s*(fl oz|[A-Za-z]+)", amount)
    if not toks or _re.sub(r"(\d[\d,]*)\s*(fl oz|[A-Za-z]+)", "", amount).strip():
        raise ValueError(f"not an amount: {amount!r}")
    out = []
    for n, u in toks:
        if u not in _UNIT:
            raise ValueError(f"unknown unit {u!r}")
        out.append((int(n.replace(",", "")), u))
    return out


def _total(parts):
    kinds = {_UNIT[u][0] for _, u in parts}
    if len(kinds) != 1:
        raise ValueError("amounts of different kinds")
    return kinds.pop(), sum(n * _UNIT[u][1] for n, u in parts)


def _write(parts):
    return " ".join(f"{n:,} {u}" for n, u in parts)


def _more_by(a, d, unit=None):
    pa, pd = _parts(a), _parts(d)
    kind, total = _total(pa + pd)
    if unit and unit not in ("mixed", "any"):
        if _UNIT.get(unit, (None,))[0] != kind or total % _UNIT[unit][1]:
            raise ValueError(f"the total isn't a whole count of {unit!r}")
        return _write([(total // _UNIT[unit][1], unit)])
    units = sorted({u for _, u in pa + pd}, key=lambda u: -_UNIT[u][1])
    out = []
    for i, u in enumerate(units):
        q, total = divmod(total, _UNIT[u][1])
        if q or (i == len(units) - 1 and not out):
            out.append((q, u))
    if total:
        raise ValueError("the total isn't a whole count of the smallest unit")
    return _write(out)


def _form(v):
    return [[n, u] for n, u in _parts(v)]


RULES = {
    "amount_more_by": {
        "result": {
            "words": "the amount d more than a: a and d together, written in the unit asked if one is asked, "
                     "otherwise in the units a and d are written in, as many of the largest as fit, then of each "
                     "smaller in turn (a unit with none is left out)",
            "run": _more_by,
            "same": _form,
        },
    },
}
