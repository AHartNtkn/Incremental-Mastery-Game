"""Grade 4: angle_measure_drawn_fill's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The drawn angle is given as its measure d, the angle the drawing
shows, in whole degrees; each step reads it off the drawing in its own way. A comparison is written "<", "=" or
">" (the angle's size against the other's).
"""


def _rel(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _reflex(d):
    return 180 < d < 360


# The corners of pattern blocks, in degrees: the triangle's, the square's, the hexagon's, and the two rhombuses' and
# the trapezoid's, which repeat these.
_BLOCKS = {30, 60, 90, 120, 150}


def _fill_check(result, d):
    return (isinstance(result, list) and len(result) > 0 and all(isinstance(x, int) and x in _BLOCKS for x in result)
            and sum(result) == d)


RULES = {
    "angle_measure_drawn_fill": {
        "result": {
            "words": "the drawn angle's measure in degrees",
            "run": lambda d: d,
            "takes": lambda d: 0 < d < 360 and d % 30 == 0,
        },
        "fill": {
            "words": "pattern block corners that exactly fill the angle with no gaps or overlaps: their measures, in "
                     "any order (any such set is right)",
            "check": _fill_check,
        },
    },
}
