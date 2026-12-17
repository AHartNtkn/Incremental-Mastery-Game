"""Grade 4: mixed_sub_from_one's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Values are written the way the problems' givens are: whole numbers as numbers, fractions "7/12", mixed numbers
"4 4/10", each as written (not reduced); a sum or a setting-up of a calculation is the list of the values it works on.
"""
from fractions import Fraction as _F


def _val(v):
    """The exact value of a whole number, a fraction "7/12" or a mixed number "4 4/10" (a whole number may be
    written as a string, "1")."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    parts = str(v).split()
    if len(parts) == 2:
        return int(parts[0]) + _frac_val(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    return _frac_val(parts[0]) if "/" in parts[0] else _F(int(parts[0]))


def _frac_val(s):
    n, d = s.split("/")
    if int(d) == 0:
        raise ValueError(s)
    return _F(int(n), int(d))


def _den(v):
    """The denominator a fraction or mixed number is written with; None for a whole number."""
    return int(str(v).rsplit("/", 1)[1]) if isinstance(v, str) and "/" in v else None


def _one_den(*vs):
    """The one denominator the numbers are written with (whole numbers have none)."""
    ds = {_den(v) for v in vs} - {None}
    if len(ds) != 1:
        raise ValueError("not one denominator")
    return ds.pop()


def _mixed(q, d):
    """q written with denominator d: a whole number, a fraction less than 1, or a mixed number."""
    w, r = divmod(q * d, d)
    if r.denominator != 1:
        raise ValueError("not a whole number of that unit")
    if w == 0:
        return f"{r.numerator}/{d}"
    return int(w) if r == 0 else f"{int(w)} {r.numerator}/{d}"


def _fraction(q, d):
    """q written as a single fraction with denominator d."""
    n = q * d
    if n.denominator != 1:
        raise ValueError("not a whole number of that unit")
    return f"{n.numerator}/{d}"


def _difference(x, y):
    d = _one_den(x, y)
    if _val(x) < _val(y):
        raise ValueError("y is more than x")
    return _mixed(_val(x) - _val(y), d)


def _value(v):
    return str(_val(v))


def _split_subtrahend(x, y):
    d = _den(y)
    w = int(_val(y))
    if d is None or w == 0 or _val(y) == w:
        raise ValueError("y is not a mixed number")
    return [x, w, _fraction(_val(y) - w, d)]



def _take_from_whole(x, y):
    d = _den(y)
    if d is None or _val(x).denominator != 1 or _val(y) > _val(x):
        raise ValueError("not a whole number and a fraction no more than it")
    return _fraction(_val(x) - _val(y), d)


def _add_parts(x, y):
    return _fraction(_val(x) + _val(y), _one_den(x, y))


RULES = {
    "mixed_sub_from_one": {
        "result": {
            "words": "x minus y, for numbers whose fractional parts share one denominator (y not more than x): the "
                     "difference written with that denominator, as a whole number, a fraction less than 1 or a mixed "
                     "number; any number equal to it counts",
            "run": _difference,
            "same": _value,
        },
        "split_subtrahend": {
            "words": "x minus a mixed number y written as two takings-away, first the whole part of y and then its "
                     "fractional part: the list of x, y's whole part and y's fractional part (as a fraction with y's "
                     "denominator)",
            "run": _split_subtrahend,
            "same": lambda v: [_value(t) for t in v],
        },
        "take_from_whole": {
            "words": "what is left of a whole after a fraction is taken from it: the whole written as a fraction with "
                     "the fraction's denominator, minus the fraction's numerator, over that denominator",
            "run": _take_from_whole,
            "same": _value,
        },
        "add_parts": {
            "words": "the fractional part of what is left of the minuend plus what is left of the whole: the two "
                     "numerators added, over their shared denominator",
            "run": _add_parts,
            "same": _value,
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

RULES["mixed_sub_from_one"]["result"]["takes"] = lambda x, y: len(str(x).split()) == 2 and _tk_parts(y)[2] == _tk_parts(x)[2] and _tk_parts(x)[1] < _tk_parts(y)[1]
