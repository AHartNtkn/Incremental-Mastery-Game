"""Grade 4: angle_measure_drawn_full_turn's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The drawn angle is given as its measure d, the angle the drawing
shows, in whole degrees; each step reads it off the drawing in its own way. A comparison is written "<", "=" or
">" (the angle's size against the other's).
"""


def _rel(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _reflex(d):
    return 180 < d < 360


def _other_side(d):
    if not 0 < d < 360:
        raise ValueError("not an angle less than a full turn")
    return 360 - d


RULES = {
    "angle_measure_drawn_full_turn": {
        "result": {
            "words": "the drawn angle's measure in degrees",
            "run": lambda d: d,
            "takes": _reflex,
        },
        "vs_straight": {
            "words": "the angle against a straight angle: \"<\", \"=\" or \">\"",
            "run": lambda d: _rel(d, 180),
        },
        "full_turn": {
            "words": "the measure of the full turn around the vertex, which the angle and the other angle there "
                     "make together: 360",
            "run": lambda d: 360,
        },
        "other_side": {
            "words": "the measure of the other angle at the vertex, the rest of the full turn, read with the "
                     "protractor",
            "run": _other_side,
        },
    },
}
