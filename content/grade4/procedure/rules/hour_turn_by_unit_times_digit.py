"""Grade 4: hour_turn_by_unit_times_digit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time is written as the problems' givens write it, "12:00" (a time on
the next turn of the clock is marked "(next)"); a count of quarter turns and degrees are whole numbers; two numbers
a step leaves to be multiplied are a list of the two.
"""
import re as _re
from fractions import Fraction as _F


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _minutes(t):
    """Minutes past 12 on a 12-hour clock, and whether the time is marked as on the next turn."""
    m = _re.fullmatch(r"\s*(\d{1,2}):(\d{2})\s*(\(next\))?\s*", t)
    if not m:
        raise ValueError(f"not a time: {t!r}")
    h, mi = int(m[1]), int(m[2])
    if not (1 <= h <= 12 and mi < 60):
        raise ValueError(f"not a time: {t!r}")
    return (h % 12) * 60 + mi, bool(m[3])


def _turn(start, end):
    """The fraction of a full turn the hour hand makes going forward from start to end."""
    (a, _), (b, nxt) = _minutes(start), _minutes(end)
    d = (b - a) % 720
    if d == 0 and nxt:
        d = 720
    return _F(d, 720)


def _quarter_count(start, end):
    q = 4 * _turn(start, end)
    if q.denominator != 1:
        raise ValueError("not a whole number of quarter turns")
    return int(q)


RULES = {
    "hour_turn_by_unit_times_digit": {
        "result": {
            "words": "how many degrees the hour hand turns going forward from the starting time to the ending time: "
                     "it makes a full turn of 360 degrees in 12 hours, so 30 degrees an hour",
            "run": lambda start, end: _out(360 * _turn(start, end)),
        },
        "quarters": {
            "words": "how many quarter turns the hour hand makes going forward from the starting time to the ending "
                     "time: one for every 3 hours",
            "run": _quarter_count,
        },
        "setup": {
            "words": "a number of quarter turns, to be written in degrees: that number and 90, the degrees in one "
                     "quarter turn, the two numbers to multiply (in either order)",
            "run": lambda n: [n, 90],
            "same": lambda v: sorted(v),
        },
    },
}
