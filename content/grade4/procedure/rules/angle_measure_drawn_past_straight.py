"""Grade 4: angle_measure_drawn_past_straight's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The drawn angle is given as its measure d, the angle the drawing
shows, in whole degrees; each step reads it off the drawing in its own way. A comparison is written "<", "=" or
">" (the angle's size against the other's).
"""


def _rel(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _reflex(d):
    return 180 < d < 360


def _past_straight(d):
    if not _reflex(d):
        raise ValueError("not more than a straight angle")
    return d - 180


RULES = {
    "angle_measure_drawn_past_straight": {
        "result": {
            "words": "the drawn angle's measure in degrees",
            "run": lambda d: d,
            "takes": _reflex,
        },
        "vs_straight": {
            "words": "the angle against a straight angle: \"<\", \"=\" or \">\"",
            "run": lambda d: _rel(d, 180),
        },
        "extend": {
            "words": "one ray extended past the vertex makes a straight angle with it, inside the angle: its "
                     "measure, 180",
            "run": lambda d: 180,
        },
        "past_straight": {
            "words": "the measure of the angle between the extended ray and the other ray, the rest of the angle "
                     "past the straight angle, read with the protractor",
            "run": _past_straight,
        },
    },
}
