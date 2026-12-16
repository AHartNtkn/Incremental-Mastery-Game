"""Grade 4: clock_angle's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time is written "h:mm"; an angle is its number of degrees; a count of
spaces is how many of the twelve spaces between the clock's numbers lie between the hands.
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


def _spaces(t):
    """Spaces from the minute hand to the hour hand, the hour hand moving on through its space as the hour passes."""
    h, m = (int(x) for x in t.split(":"))
    return abs((h % 12 + _F(m, 60)) - _F(m, 5))


def _angle(t):
    a = _spaces(t) * 30
    return _num(min(a, 360 - a))


RULES = {
    "clock_angle": {
        "result": {
            "words": "the smaller of the two angles between the hands: 30° for each space between the numbers the "
                     "hands point to (the hour hand moving on through its space as the hour passes), or what is "
                     "left of 360° the other way round, whichever is smaller",
            "run": lambda t: _angle(t),
            "same": _k,
        },
        "space": {
            "words": "the angle from one number on the clock to the next: the full turn, 360°, cut into 12 equal parts",
            "run": lambda: 30,
        },
        "spaces": {
            "words": "how many spaces between numbers lie between where the minute hand and the hour hand point at "
                     "that time (the hour hand moving on through its space as the hour passes)",
            "run": lambda t: _num(_spaces(t)),
            "same": _k,
        },
        "smaller": {
            "words": "the smaller of the two angles the hands make, one each way round",
            "run": lambda a, b: min(a, b, key=_q),
            "same": _k,
        },
    },
}
