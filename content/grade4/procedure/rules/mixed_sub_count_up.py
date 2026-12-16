"""Grade 4: mixed_sub_count_up's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


def _difference(x, y):
    d = _one_den(x, y)
    if _val(x) < _val(y):
        raise ValueError("y is more than x")
    return _mixed(_val(x) - _val(y), d)


def _value(v):
    return str(_val(v))



def _set_up(x, y):
    _one_den(x, y)
    return [y, x]


def _missing_addend(start, target):
    if _val(target) < _val(start):
        raise ValueError("target is less than start")
    return _mixed(_val(target) - _val(start), _one_den(start, target))


RULES = {
    "mixed_sub_count_up": {
        "result": {
            "words": "x minus y, for numbers whose fractional parts share one denominator (y not more than x): the "
                     "difference written with that denominator, as a whole number, a fraction less than 1 or a mixed "
                     "number; any number equal to it counts",
            "run": _difference,
            "same": _value,
        },
        "set_up": {
            "words": "x minus y turned into a missing addend, y plus what makes x: the list of where the counting up "
                     "starts (y) and where it ends (x)",
            "run": _set_up,
            "same": lambda v: [_value(t) for t in v],
        },
        "missing_addend": {
            "words": "what must be added to the start to reach the target: the target minus the start, written with "
                     "their shared denominator",
            "run": _missing_addend,
            "same": _value,
        },
    },
}
