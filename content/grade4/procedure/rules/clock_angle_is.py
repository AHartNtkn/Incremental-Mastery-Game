"""Grade 4: clock_angle_is's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time is written "h:mm"; where a hand points is the number on the clock
it points to, a mixed number where it is between two numbers; an angle is its number of degrees.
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


def _positions(t):
    h, m = (int(x) for x in t.split(":"))
    return {"hour": _num(h % 12 + _F(m, 60) or 12), "minute": _num(_F(m, 5) or 12)}


def _makes(hour, minute, d):
    a = abs(_q(hour) - _q(minute)) % 12 * 30
    return min(a, 360 - a) == _q(d)


RULES = {
    "clock_angle_is": {
        "result": {
            "words": "true if the smaller angle between the hands at that time is d°, false if not; the hour hand "
                     "moves on from its number as the hour passes",
            "run": lambda t, d: _makes(**_positions(t), d=d),
        },
        "positions": {
            "words": "where each hand points at that time, as a number on the clock: the minute hand at the minutes "
                     "divided by 5, the hour hand at the hour and as far on toward the next number as the minutes are "
                     "of an hour",
            "run": lambda t: _positions(t),
            "same": lambda v: {k: _k(x) for k, x in v.items()},
        },
        "decide": {
            "words": "true if the smaller angle between the hands, 30° for each space between where they point, is "
                     "d°, false if not",
            "run": lambda hour, minute, d: _makes(hour, minute, d),
        },
    },
}
