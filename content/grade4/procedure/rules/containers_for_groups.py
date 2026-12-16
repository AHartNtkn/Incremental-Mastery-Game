"""Grade 4: containers_for_groups's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Sizes are whole numbers, fractions ("2/3") or mixed numbers.
"""
from fractions import Fraction as _F


def _q(v):
    """A number as written (a whole number, "29.2", "7/12", "4 4/10", "40,203") as an exact fraction."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, float)):
        return _F(v)
    parts = str(v).replace(",", "").split()
    if len(parts) == 2:
        return _F(parts[0]) + _F(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    return _F(parts[0])


def _num(q):
    """An exact number as a whole number where it is one, otherwise as a fraction or mixed number."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _k(v):
    """A number in a form that two equal numbers share, however each is written."""
    return str(_q(v))


def _fewest(total, c):
    n = _q(total) / _q(c)
    return int(-(-n.numerator // n.denominator))


RULES = {
    "containers_for_groups": {
        "result": {
            "words": "the fewest containers that hold all the groups together: the total (the number of groups "
                     "times one group's size) divided by what one container holds, a part left over needing one "
                     "more container",
            "run": lambda k, x, c: _fewest(_q(k) * _q(x), c),
        },
        "containers": {
            "words": "the fewest containers that hold the total: the total divided by what one container holds, a "
                     "part left over needing one more container",
            "run": lambda total, c: _fewest(total, c),
        },
    },
}
