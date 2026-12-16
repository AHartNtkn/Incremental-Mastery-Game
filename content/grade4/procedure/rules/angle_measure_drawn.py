"""Grade 4: angle_measure_drawn's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The drawn angle is given as its measure d, the angle the drawing
shows, in whole degrees; each step reads it off the drawing in its own way. A comparison is written "<", "=" or
">" (the angle's size against the other's).
"""

# The corners of pattern blocks, in degrees: the triangle's, the square's, the hexagon's, and the two rhombuses' and
# the trapezoid's, which repeat these.
_BLOCKS = {30, 60, 90, 120, 150}


def _rel(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _fill_check(result, d):
    return (isinstance(result, list) and result and all(isinstance(x, int) and x in _BLOCKS for x in result)
            and sum(result) == d)


def _scales(d):
    if not 0 < d <= 180:
        raise ValueError("a half-turn protractor reads only angles up to a straight angle")
    return [d, 180 - d]


def _pick(readings, relation):
    want = [r for r in readings if _rel(r, 90) == relation]
    if len(set(want)) != 1:
        raise ValueError("the comparison doesn't single out one reading")
    return want[0]


def _past_straight(d):
    if not 180 < d < 360:
        raise ValueError("not more than a straight angle")
    return d - 180


def _other_side(d):
    if not 0 < d < 360:
        raise ValueError("not an angle less than a full turn")
    return 360 - d


RULES = {
    "angle_measure_drawn": {
        "result": {
            "words": "the drawn angle's measure in degrees",
            "run": lambda d: d,
        },
        "vs_straight": {
            "words": "the angle against a straight angle: \"<\", \"=\" or \">\"",
            "run": lambda d: _rel(d, 180),
        },
        "vs_right": {
            "words": "the angle against a right angle: \"<\", \"=\" or \">\"",
            "run": lambda d: _rel(d, 90),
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
        "fill": {
            "words": "pattern block corners that exactly fill the angle with no gaps or overlaps: their measures, in "
                     "any order (any such set is right)",
            "check": _fill_check,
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
        "add": {
            "words": "the measures of the parts that fill the angle added together",
            "run": lambda parts: sum(parts),
        },
    },
}
