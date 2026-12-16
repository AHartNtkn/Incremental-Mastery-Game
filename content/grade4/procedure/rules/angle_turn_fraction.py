"""Grade 4: angle_turn_fraction's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Angles are whole numbers of degrees; a fraction is written "a/b".
"""
from fractions import Fraction as _F


def _write(q):
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _value(v):
    if isinstance(v, int):
        return _F(v)
    a, b = v.split("/")
    return _F(int(a), int(b))


def _values(v):
    """Equal fractions are the same answer; several answers that are all one fraction are that fraction."""
    return sorted({_write(_value(x)) for x in (v if isinstance(v, list) else [v])})


def _unit(d, turn):
    if d <= 0 or turn % d:
        raise ValueError("a whole number of such angles doesn't make the turn")
    return f"1/{turn // d}"


RULES = {
    "angle_turn_fraction": {
        "result": {
            "words": "the fraction of a full turn the angle is: its degrees out of the full turn's 360 (any "
                     "fraction equal to it is right)",
            "run": lambda d: _write(_F(d, 360)),
            "same": _values,
        },
        "full_turn": {
            "words": "the measure of a full turn: 360",
            "run": lambda d: 360,
        },
        "as_fraction": {
            "words": "the angle as a fraction of the turn, each degree one part: the angle's degrees over the turn's",
            "run": lambda d, turn: f"{d}/{turn}",
        },
        "unit_fraction": {
            "words": "where a whole number of such angles make the turn, the angle is one of them: 1 over that number",
            "run": _unit,
        },
    },
}
