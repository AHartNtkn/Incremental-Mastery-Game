"""Grade 4: compose_units's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A place-value unit is named in words ("hundredths", "ten thousands");
an amount is written as counts of units, largest first ("1 tenth 2 hundredths"), or as a record of the count of each
place value ({"0.1": 1, "0.01": 2}). A split into tens of a unit is
written {"groups": how many groups of ten, "left": how many are left over, "unit": the unit}.
"""

_LADDER = ["thousandth", "hundredth", "tenth", "one", "ten", "hundred", "thousand", "ten thousand",
           "hundred thousand", "million", "ten million", "hundred million", "billion"]


def _singular(unit):
    u = unit.strip()
    return u[:-1] if u.endswith("s") and u[:-1] in _LADDER else u


def _name(n, unit):
    """n of a unit, the unit plural unless n is 1."""
    return f"{n} {unit if n == 1 else unit + 's'}"


def _next(unit):
    u = _singular(unit)
    return _LADDER[_LADDER.index(u) + 1]


def _trade(groups, left, unit):
    out = _name(groups, _next(unit))
    return f"{out} {_name(left, _singular(unit))}" if left else out


def _power(p):
    """The power of ten a place value such as "100" or "0.01" is."""
    from fractions import Fraction
    q, k = Fraction(p), 0
    while q >= 10:
        q, k = q / 10, k + 1
    while q < 1:
        q, k = q * 10, k - 1
    if q != 1:
        raise ValueError(p)
    return k


def _terms(v):
    """An amount as its non-zero counts, by unit: [[unit, count]], largest unit first."""
    if isinstance(v, dict):  # {place value: count}, as {"1": 20, "0.1": 7}
        v = " ".join(f"{n} {_LADDER[_LADDER.index('one') + _power(p)]}" for p, n in v.items())
    if not isinstance(v, str):
        raise ValueError(v)
    out, toks, i = {}, v.split(), 0
    while i < len(toks):
        n, j = int(toks[i]), i + 1
        while j < len(toks) and not toks[j].isdigit():
            j += 1
        u = _singular(" ".join(toks[i + 1:j]))
        if u not in _LADDER:
            raise ValueError(v)
        out[u] = out.get(u, 0) + n
        i = j
    return sorted(([u, n] for u, n in out.items() if n), key=lambda t: -_LADDER.index(t[0]))


RULES = {
    "compose_units": {
        "result": {
            "words": "the count as groups of ten, each group one of the next larger unit, and what is left over of "
                     "the first unit (left out when none is left)",
            "run": lambda c, u: _trade(c // 10, c % 10, u),
            "same": _terms,
        },
        "group": {
            "words": "the count split into as many groups of ten as it holds, and how many are left over",
            "run": lambda c, u: {"groups": c // 10, "left": c % 10, "unit": u},
        },
        "trade": {
            "words": "each group of ten of the unit traded for one of the next larger unit, with what was left over "
                     "of the first unit beside it",
            "run": lambda groups, left, unit: _trade(groups, left, unit),
            "same": _terms,
        },
    },
}
