"""Grade 4: hour_turn's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time is written as the problems' givens write it, "6:00" (a time on
the next turn of the clock is marked "(next)"); a fraction of a full turn is a fraction "1/2"; degrees are a whole
number, and so is a count of quarter turns; the angles to add, and two numbers a step leaves to be multiplied,
are a list.
"""
import re as _re
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value as the problems write it: 12, "1,000", "4.50", "3/4" or "1 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _num_same(v):
    return str(_val(v))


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


def _degrees(start, end):
    return _out(360 * _turn(start, end))


def _quarters(turn):
    q = _val(turn) * 4
    if q.denominator != 1 or q < 1:
        raise ValueError("not a whole number of quarter turns")
    return [90] * int(q)


def _quarter_count(start, end):
    q = 4 * _turn(start, end)
    if q.denominator != 1:
        raise ValueError("not a whole number of quarter turns")
    return int(q)


RULES = {
    "hour_turn": {
        "result": {
            "words": "how many degrees the hour hand turns going forward from the starting time to the ending time: "
                     "it makes a full turn of 360 degrees in 12 hours, so 30 degrees an hour",
            "run": _degrees,
        },
        "turn": {
            "words": "the fraction of a full turn the hour hand makes going forward from the starting time to the "
                     "ending time: the hours between them out of 12",
            "run": lambda start, end: _out(_turn(start, end)),
            "same": _num_same,
        },
        "quarters": {
            "words": "a whole number of quarter turns written in degrees: 90 degrees for each quarter turn, the angles "
                     "to add (one quarter turn is 90 degrees)",
            "run": _quarters,
            "same": lambda v: v if isinstance(v, list) else [v],
        },
        "add": {
            "words": "angles that together make the turn: their sum, in degrees",
            "run": lambda xs: _out(sum(_val(x) for x in xs)),
            "same": _num_same,
        },
        "quarter_count": {
            "words": "how many quarter turns the hour hand makes going forward from the starting time to the ending "
                     "time: one for every 3 hours",
            "run": _quarter_count,
        },
        "setup": {
            "words": "a number of quarter turns, to be written in degrees: that number and 90, the degrees in one "
                     "quarter turn, the two numbers to multiply (in either order)",
            "run": lambda n: [n, 90],
            "same": lambda v: sorted(v) if isinstance(v, list) else v,
        },
    },
}
