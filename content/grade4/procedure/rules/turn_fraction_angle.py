"""Grade 4: turn_fraction_angle's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "a/b"; an angle is its number of degrees, a
whole number where it is one, otherwise a fraction "a/b".
"""
from fractions import Fraction as _F


def _frac(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip()
    if " " in s:
        w, f = s.split()
        return int(w) + _F(f)
    return _F(s)


def _out(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


RULES = {
    "turn_fraction_angle": {
        "result": {
            "words": "the turn in degrees: the fraction of the full turn's 360 degrees",
            "run": lambda f: _out(_frac(f) * 360),
            "same": lambda v: str(_frac(v)),
        },
        "full_turn": {
            "words": "the measure of a full turn in degrees: 360",
            "run": lambda: 360,
        },
        "part": {
            "words": "the fraction of the full turn's degrees: the full turn's degrees times the fraction",
            "run": lambda f, turn: _out(_frac(f) * _frac(turn)),
            "same": lambda v: str(_frac(v)),
        },
    },
}
