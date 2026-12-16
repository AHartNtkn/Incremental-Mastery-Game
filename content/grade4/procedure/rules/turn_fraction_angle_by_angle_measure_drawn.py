"""Grade 4: turn_fraction_angle_by_angle_measure_drawn's step rules (P step 3, "Each step's rule"; format and checker
in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "a/b". A drawn angle is written as its measure in
whole degrees, the way angle_measure_drawn's problems give it; that skill then reads the measure off the drawing.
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


def _degrees(f):
    q = _frac(f) * 360
    if q.denominator != 1:
        raise ValueError("not a whole number of degrees")
    return int(q)


RULES = {
    "turn_fraction_angle_by_angle_measure_drawn": {
        "result": {
            "words": "the turn in degrees: the angle the turn makes, measured",
            "run": _degrees,
        },
        "make": {
            "words": "the angle that the fraction of a full turn makes, drawn from a first ray turned through that "
                     "fraction of a full turn about the vertex",
            "run": _degrees,
        },
    },
}
