"""Grade 4: elapsed_time's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time is written as the problems write it ("6:00 a.m.", "14:30"); a
unit of time is its name ("min", "h"); the elapsed time is a number of the unit the problem names, a whole number
as a number, else a fraction "n/d". Every step of the skill's solutions is in the base or a step of convert, so the
skill has only its result.
"""
import re as _re
from fractions import Fraction as _F

_SECONDS = {"s": 1, "sec": 1, "second": 1, "min": 60, "minute": 60, "h": 3600, "hr": 3600, "hour": 3600,
            "day": 86400, "d": 86400}


def _clock(t):
    """Seconds after midnight of a time on a clock."""
    m = _re.fullmatch(r"\s*(\d{1,2}):(\d{2})(?::(\d{2}))?\s*([ap])?\.?\s*(?:m\.?)?\s*", str(t).lower())
    if not m:
        raise ValueError(f"not a time: {t!r}")
    h, mi, s = int(m[1]), int(m[2]), int(m[3] or 0)
    if m[4]:
        if not 1 <= h <= 12:
            raise ValueError(t)
        h = h % 12 + (12 if m[4] == "p" else 0)
    if h > 23 or mi > 59 or s > 59:
        raise ValueError(t)
    return h * 3600 + mi * 60 + s


def _unit(u):
    u = str(u).strip().lower()
    for name in (u, u[:-1] if u.endswith("s") else u):
        if name in _SECONDS:
            return _SECONDS[name]
    raise ValueError(f"not a unit of time: {u!r}")


def _elapsed(start, end, unit):
    gap = (_clock(end) - _clock(start)) % 86400
    q = _F(gap, _unit(unit))
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


RULES = {
    "elapsed_time": {
        "result": {
            "words": "the time from the start to the end (the end the next time the clock shows it after the start), "
                     "as a number of the unit",
            "run": _elapsed,
        },
    },
}
