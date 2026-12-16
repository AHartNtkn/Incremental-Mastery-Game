"""Grade 4: unit_times_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a count of one place-value unit is a
record keyed by the unit's value, {"100": 36} for 36 hundreds. A count of a unit and the number it makes are the
same result, since the skill produces both. A step that rewrites the product for later steps produces the list of
its factors, each a whole number or a count of a unit.
"""


def _val(x):
    """The number a value is: a whole number, or counts of place-value units ({"100": 3} is 300)."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return x
    if isinstance(x, dict) and x:
        return sum(int(u) * c for u, c in x.items())
    raise ValueError(x)


def _one_unit(x):
    """(unit, count) of a count of one place-value unit; a whole number is a count of ones."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return 1, x
    if isinstance(x, dict) and len(x) == 1:
        (u, c), = x.items()
        u = int(u)
        if u < 1 or str(u) != "1" + "0" * (len(str(u)) - 1) or isinstance(c, bool) or not isinstance(c, int):
            raise ValueError(x)
        return u, c
    raise ValueError(x)


def _is_power_of_ten(n):
    return isinstance(n, int) and not isinstance(n, bool) and n >= 1 and str(n) == "1" + "0" * (len(str(n)) - 1)


def _rewrite_check(result, a, b):
    """The product's factors: their values multiply to a × b, and each is a or b itself, one of them read as a count
    of its unit, that count alone, or a power of ten."""
    if not isinstance(result, list) or len(result) < 2:
        return False
    allowed = set()
    for f in (a, b):
        u, c = _one_unit(f) if isinstance(f, dict) else _split(f)
        allowed |= {_val(f), c}
    prod = 1
    for x in result:
        if isinstance(x, dict):
            _one_unit(x)
            if _val(x) not in (_val(a), _val(b)):
                return False
        elif not (x in allowed or _is_power_of_ten(x)):
            return False
        prod *= _val(x)
    return prod == _val(a) * _val(b)


def _split(n):
    """A whole number as (unit, count): its largest power-of-ten unit that divides it."""
    u = 1
    while n and n % (u * 10) == 0:
        u *= 10
    return u, n // u


def _times_check(result, a, b):
    """Counts of two units multiplied: the product of the counts, as a count of the unit the two units make; or the
    number that is."""
    (ua, ca), (ub, cb) = _one_unit(a), _one_unit(b)
    if isinstance(result, dict):
        return _one_unit(result) == (ua * ub, ca * cb)
    return _val(result) == ua * ca * ub * cb


def _combine(count, unit):
    if not _is_power_of_ten(unit):
        raise ValueError(unit)
    return {str(unit): count}


RULES = {
    "unit_times_unit": {
        "result": {
            "words": "c of one place-value unit times d of another: the counts multiplied, as a count of the unit the "
                     "two units multiplied make (tens times tens make hundreds), and that many of the unit written "
                     "as a number",
            "run": lambda a, b: _val(a) * _val(b),
            "same": _val,
        },
        "rewrite": {
            "words": "the product rewritten as a product of factors that are the numbers themselves, the numbers read "
                     "as counts of their units, those counts, or powers of ten, all of them multiplying to the same "
                     "product",
            "check": _rewrite_check,
        },
        "times": {
            "words": "a count of one place-value unit times a count of another: the counts multiplied, as a count of "
                     "the unit the two units multiplied make",
            "check": _times_check,
        },
        "counts": {
            "words": "the counts of two place-value units multiplied, without their units",
            "run": lambda a, b: _one_unit(a)[1] * _one_unit(b)[1],
        },
        "combine": {
            "words": "the product of the counts, as a count of the unit the product of the units makes",
            "run": _combine,
        },
    },
}
