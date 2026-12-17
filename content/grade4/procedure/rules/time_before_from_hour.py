"""Grade 4: time_before_from_hour's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time is written as the problems write it ("3:40", "11:40 a.m."); a
length of time is written as they write it ("4 hours", "20 min"). The step that moves the time up to the next whole
hour gives the pair [that hour, the minutes moved], the time written as the hour less those minutes. Taking a length
of time from a time is a step of time_before, whose rule it uses.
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


def _before(t, d):
    m, half = _clock(t)
    return _show(m - _length(d), half)



def _to_hour(t):
    m, half = _clock(t)
    up = (-m) % 60
    if not up:
        raise ValueError("the time is already on the hour")
    return [_show(m + up, half), f"{up} min"]


def _same_pair(v):
    return (_clock(v[0]), _length(v[1]))


def _off_hour(t, d):
    return _clock(t)[0] % 60 != 0


RULES = {
    "time_before_from_hour": {
        "result": {
            "words": "the time that long before the given time, found by moving the time up to the next whole hour, "
                     "taking the length of time from that hour, and taking off again the minutes moved up",
            "run": _before,
            "takes": _off_hour,
        },
        "to_hour": {
            "words": "a time not on the hour written as the next whole hour less the minutes up to it: that hour "
                     "and those minutes",
            "run": _to_hour,
            "same": _same_pair,
        },
    },
}
