"""Grade 4: angle_from_corners' step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A corner is named by its shape ("square", "regular hexagon"); an
angle's measure is a whole number of degrees.
"""
import re as _re
from fractions import Fraction as _F

_SIDES = {"triangle": 3, "quadrilateral": 4, "pentagon": 5, "hexagon": 6, "heptagon": 7, "octagon": 8,
          "nonagon": 9, "decagon": 10, "dodecagon": 12}


def _corner(shape):
    """The measure of a corner of a shape whose every corner is the same size: a regular polygon."""
    s = " ".join(shape.lower().split())
    if s in ("square", "rectangle"):
        return 90
    if s == "equilateral triangle":
        return 60
    m = _re.fullmatch(r"regular (\w+)", s)
    if not m or m.group(1) not in _SIDES:
        raise ValueError(f"no single corner size for {shape!r}")
    n = _SIDES[m.group(1)]
    q = _F(180 * (n - 2), n)
    if q.denominator != 1:
        raise ValueError("not a whole number of degrees")
    return int(q)


RULES = {
    "angle_from_corners": {
        "result": {
            "words": "the measure of the angle the corners fill together: the sum of each corner's measure",
            "run": lambda corners: sum(_corner(c) for c in corners),
        },
        "corner": {
            "words": "the measure of one corner of the shape: a rectangle's or square's is a right angle; a regular "
                     "polygon's, with n sides, is (n − 2) straight angles shared among its n corners",
            "run": _corner,
        },
        "add": {
            "words": "the measures of the corners added together",
            "run": lambda parts: sum(parts),
        },
    },
}
