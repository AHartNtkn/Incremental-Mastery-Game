"""Grade 4: mixed_add_make_one's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: whole numbers as
numbers, fractions "7/12", mixed numbers "4 4/10". The skill doesn't ask for a particular form of the sum, so a
fraction part in larger units ("6 1/2" for "6 3/6") is the same result.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a fraction "7/12" or a mixed number "4 4/10"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if not isinstance(v, str):
        raise ValueError(v)
    parts = v.split()
    if len(parts) == 1:
        return _F(parts[0]) if "/" in parts[0] else _F(int(parts[0]))
    if len(parts) == 2 and "/" not in parts[0] and "/" in parts[1]:
        return int(parts[0]) + _F(parts[1])
    raise ValueError(v)


def _flat(xs):
    out = []
    for x in xs:
        out += _flat(x) if isinstance(x, list) else [x]
    return out


def _den(v):
    return int(v.split("/")[1]) if isinstance(v, str) and "/" in v else None


def _mixed(q, d):
    """q written as a whole number, or as a mixed number (a fraction below 1) with denominator d."""
    w, r = divmod(q, 1)
    if r == 0:
        return int(w)
    n = r * d
    if n.denominator != 1:
        d = r.denominator
        n = r.numerator
    s = f"{int(n)}/{d}"
    return f"{int(w)} {s}" if w else s


def _sum(xs):
    xs = _flat(xs)
    ds = [_den(x) for x in xs if _den(x)]
    return _mixed(sum((_value(x) for x in xs), _F(0)), max(ds) if ds else 1)


def _same(v):
    return str(_value(v))


def _wholes_first(xs):
    """The first addend with every other addend's whole number added on, then the others' fractions."""
    xs = _flat(xs)
    first, rest = _value(xs[0]), [_value(x) for x in xs[1:]]
    wholes = sum(int(r) for r in rest)
    fracs = [r - int(r) for r in rest]
    if any(f == 0 for f in fracs):
        raise ValueError("an addend with no fraction part")
    d = [_den(x) for x in xs]
    return [_mixed(first + wholes, d[0])] + [_mixed(f, dd) for f, dd in zip(fracs, d[1:])]


RULES = {
    "mixed_add_make_one": {
        "result": {
            "words": "the sum of the numbers: the whole numbers added, and the fractions added, with any whole "
                     "they make counted as one more whole; written in any form equal to it",
            "run": _sum,
            "same": _same,
        },
        "combine": {
            "words": "a whole number and fractions added (fractions that make exactly one whole counted as one "
                     "more whole, a fraction below one written beside the whole number): their sum, as a whole "
                     "or a mixed number",
            "run": _sum,
            "same": _same,
        },
        "wholes_first": {
            "words": "the addends with every whole number but the first addend's moved onto the first addend: the "
                     "first addend with those whole numbers added, then the fractions left over",
            "run": _wholes_first,
            "same": lambda v: [_same(x) for x in v],
        },
    },
}


# ---- what the skill takes (its definition's takes), for picking among the methods of its question (procedure/rules.py)
from fractions import Fraction as _TF


def _tk_parts(v):
    """(whole, numerator, denominator) of a whole number, "a/b" or "w a/b"; numerator and denominator None for a
    whole number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, None, None
    p = str(v).strip().split()
    w = int(p[0]) if len(p) == 2 else 0
    f = p[-1]
    if "/" not in f:
        return int(f), None, None
    n, d = f.split("/")
    return w, int(n), int(d)


def _tk_val(v):
    w, n, d = _tk_parts(v)
    return _TF(w) + (_TF(n, d) if d else 0)


def _tk_is_fraction(v):
    w, n, d = _tk_parts(v)
    return d is not None and len(str(v).split()) == 1


def _tk_single_digit_times_power_of_ten(n):
    t = str(n)
    return t[0] != "0" and set(t[1:]) <= {"0"}

RULES["mixed_add_make_one"]["result"]["takes"] = lambda xs: sum((_TF(_tk_parts(v)[1], _tk_parts(v)[2]) if _tk_parts(v)[2] else 0) for v in xs) >= 1
