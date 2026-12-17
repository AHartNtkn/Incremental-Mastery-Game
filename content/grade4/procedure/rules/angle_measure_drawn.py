"""Grade 4: angle_measure_drawn's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The drawn angle is given as its measure d, the angle the drawing
shows, in whole degrees; each step reads it off the drawing in its own way. A comparison is written "<", "=" or
">" (the angle's size against the other's).
"""


def _rel(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _reflex(d):
    return 180 < d < 360


def _scales(d):
    if not 0 < d <= 180:
        raise ValueError("a half-turn protractor reads only angles up to a straight angle")
    return [d, 180 - d]


def _pick(readings, relation):
    want = [r for r in readings if _rel(r, 90) == relation]
    if len(set(want)) != 1:
        raise ValueError("the comparison doesn't single out one reading")
    return want[0]


RULES = {
    "angle_measure_drawn": {
        "result": {
            "words": "the drawn angle's measure in degrees",
            "run": lambda d: d,
            "takes": lambda d: 0 < d <= 180,
        },
        "vs_right": {
            "words": "the angle against a right angle: \"<\", \"=\" or \">\"",
            "run": lambda d: _rel(d, 90),
        },
        "scales": {
            "words": "the protractor's centre on the vertex and its zero line along one ray: the two numbers where "
                     "the other ray crosses its two scales, the measure and what it lacks of a straight angle, in "
                     "any order",
            "run": _scales,
            "same": lambda v: sorted(v),
        },
        "pick": {
            "words": "of the two scale readings, the one on the same side of a right angle as the angle is",
            "run": _pick,
        },
    },
}
