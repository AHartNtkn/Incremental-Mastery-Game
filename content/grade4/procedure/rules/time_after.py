"""Grade 4: time_after's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time is written as the problems write it ("7:05 a.m."); a length of
time is written as they write it ("15 min", or a list of its parts); a count of hours or of minutes is a number.
"""
import re as _re

_MINUTES = {"min": 1, "minute": 1, "h": 60, "hr": 60, "hour": 60}


def _clock(t):
    """A time on a 12-hour clock: (minutes after 12:00, "a.m." or "p.m." or None where the time doesn't say)."""
    m = _re.fullmatch(r"\s*(\d{1,2}):(\d{2})\s*([ap])?\.?\s*(?:m\.?)?\s*", str(t).lower())
    if not m or not 1 <= int(m[1]) <= 12 or int(m[2]) > 59:
        raise ValueError(f"not a time: {t!r}")
    return int(m[1]) % 12 * 60 + int(m[2]), (m[3] + ".m.") if m[3] else None


def _show(minutes, half):
    """minutes after 12:00 of the half-day `half` (which may be None) written as a time: "8:20 a.m."."""
    turns, minutes = divmod(minutes, 720)
    if half and turns % 2:
        half = "p.m." if half == "a.m." else "a.m."
    h, m = divmod(minutes, 60)
    return f"{h or 12}:{m:02d}" + (f" {half}" if half else "")


def _length(d):
    """A length of time ("45 minutes", "1 h", or a list of such parts) in minutes."""
    if isinstance(d, list):
        return sum(_length(x) for x in d)
    toks = _re.findall(r"(\d+)\s*([a-z]+)", str(d).lower())
    if not toks:
        raise ValueError(f"not a length of time: {d!r}")
    total = 0
    for n, u in toks:
        u = u.rstrip("s") if u.rstrip("s") in _MINUTES else u
        total += int(n) * _MINUTES[u]
    return total


def _after(t, d):
    m, half = _clock(t)
    return _show(m + _length(d), half)


def _join(h, m):
    """h hours and m minutes after 12:00 written as a time, 60 minutes making an hour."""
    return _show((h % 12) * 60 + m, None)


def _reading(v):
    """A time as the clock shows it, without a.m. or p.m."""
    return _show(_clock(v)[0], None)


RULES = {
    "time_after": {
        "result": {
            "words": "the time that long after the given time: the length of time added to the time, 60 minutes "
                     "making an hour and the clock starting again after 12 (a.m. turning to p.m. and back)",
            "run": _after,
        },
        "join": {
            "words": "a number of hours and a number of minutes written as the time on the clock: the hours, then "
                     "the minutes as two digits, 60 minutes making an hour",
            "run": _join,
            "same": _reading,
        },
    },
}
