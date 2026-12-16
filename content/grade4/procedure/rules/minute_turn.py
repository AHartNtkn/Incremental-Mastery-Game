"""Grade 4: minute_turn's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A time span is a whole number of the unit given beside it; a turn is a
number of degrees. A step that only sets up a calculation for a later step produces the list of the two numbers it
works on: [how many times, the known span] to multiply, or [the known span, into how many parts] to divide.
"""
from fractions import Fraction as _F

# The minute hand goes once round, 360 degrees, in 60 minutes: 6 degrees a minute, so 30 degrees for each 5 minutes
# between two of the clock's numbers.
_DEGREES_PER = {"second": _F(1, 10), "minute": _F(6), "hour": _F(360)}
_ALIAS = {"s": "second", "sec": "second", "min": "minute", "h": "hour", "hr": "hour"}


def _per(unit):
    u = unit[:-1] if unit.endswith("s") and unit not in _ALIAS else unit
    return _DEGREES_PER[_ALIAS.get(u, u)]


def _num(q):
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _val(v):
    if isinstance(v, bool):
        raise ValueError(v)
    return _F(v.replace(",", "")) if isinstance(v, str) else _F(v)


def _known(span):
    """A span the clock's numbers mark: a whole number of 5 minutes."""
    return _val(span) > 0 and _val(span) % 5 == 0


def _known_turn(span):
    if not _known(span):
        raise ValueError("not a span the clock's numbers mark")
    return _num(_val(span) / 5 * 30)


def _as_multiple(result, amount):
    k, span = result
    return _known(span) and _val(k) > 1 and _val(k).denominator == 1 and _val(k) * _val(span) == _val(amount)


def _as_part(result, amount):
    span, k = result
    return _known(span) and _val(k) > 1 and _val(k).denominator == 1 and _val(span) / _val(k) == _val(amount)


RULES = {
    "minute_turn": {
        "result": {
            "words": "the degrees the minute hand turns over the span: 6 degrees for each minute, the hand going once "
                     "round, 360 degrees, in 60 minutes",
            "run": lambda amount, unit: _num(_val(amount) * _per(unit)),
            "same": lambda v: str(_val(v)),
        },
        "as_multiple": {
            "words": "a span of minutes written as a whole number of times a span the clock's numbers mark (a "
                     "whole number of 5 minutes): [how many times, that span]",
            "check": _as_multiple,
        },
        "as_part": {
            "words": "a span of minutes written as a span the clock's numbers mark (a whole number of 5 minutes) cut "
                     "into equal parts: [that span, into how many parts]",
            "check": _as_part,
        },
        "known_turn": {
            "words": "a span of minutes the clock's numbers mark: the degrees the minute hand turns over it, 30 "
                     "degrees for each 5 minutes (each twelfth of the way round)",
            "run": _known_turn,
            "same": lambda v: str(_val(v)),
        },
        "scale_up": {
            "words": "how many times the known span and the turn over the known span: that many times the turn",
            "run": lambda k, turn: _num(_val(k) * _val(turn)),
            "same": lambda v: str(_val(v)),
        },
        "scale_down": {
            "words": "the turn over the known span and into how many parts the span was cut: the turn divided by that "
                     "many",
            "run": lambda turn, k: _num(_val(turn) / _val(k)),
            "same": lambda v: str(_val(v)),
        },
    },
}
