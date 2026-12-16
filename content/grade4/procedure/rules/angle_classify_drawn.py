"""Grade 4: angle_classify_drawn's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A drawn angle is {"rays": [[vertex, point], [vertex, point]]}, points
[x, y]. A comparison is written "<", "=" or ">" (the angle's size against the other's); a measure is a whole number
of degrees, read to the nearest degree as a protractor reads it.
"""
import math as _math

_KINDS = ("acute", "right", "obtuse", "straight")


def _measure(angle):
    (v, p), (w, q) = angle["rays"]
    if v != w:
        raise ValueError("the rays don't share their endpoint")
    a = (p[0] - v[0], p[1] - v[1])
    b = (q[0] - w[0], q[1] - w[1])
    c = (a[0] * b[0] + a[1] * b[1]) / (_math.hypot(*a) * _math.hypot(*b))
    return round(_math.degrees(_math.acos(max(-1.0, min(1.0, c)))))


def _rel(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _by_measure(m):
    if not 0 < m <= 180:
        raise ValueError("not an angle of one of the four kinds")
    return "acute" if m < 90 else "right" if m == 90 else "obtuse" if m < 180 else "straight"


def _classify(relation=None, measure=None, straight=None):
    if straight is True:
        return "straight"
    if measure is not None:
        return _by_measure(measure)
    if isinstance(relation, str):
        return {"<": "acute", "=": "right", ">": "obtuse"}[relation]
    r90, r180 = relation
    if r180 == "=":
        return "straight"
    if r180 != "<":
        raise ValueError("more than a straight angle")
    return {"<": "acute", "=": "right", ">": "obtuse"}[r90]


def _compare_measure_check(result, measure):
    r90, r180 = _rel(measure, 90), _rel(measure, 180)
    return result == [r90, r180] or (r90 != ">" and result == r90)


RULES = {
    "angle_classify_drawn": {
        "result": {
            "words": "the angle's kind: acute if less than a right angle, right if equal to one, obtuse if greater "
                     "than a right angle and less than a straight angle, straight if its rays make one line",
            "run": lambda angle: _by_measure(_measure(angle)),
        },
        "compare_right": {
            "words": "the drawn angle against a right angle (a right angle's corner laid on the vertex along one "
                     "ray): \"<\" if the other ray falls inside it, \"=\" if along its other side, \">\" if outside",
            "run": lambda angle: _rel(_measure(angle), 90),
        },
        "measure": {
            "words": "the drawn angle's measure in whole degrees, read with a protractor (to the nearest degree)",
            "run": _measure,
        },
        "line_test": {
            "words": "whether the angle's two rays and its vertex lie on one line, the rays going opposite ways",
            "run": lambda angle: _measure(angle) == 180,
        },
        "compare_measure": {
            "words": "the measure against a right angle's measure and a straight angle's, written [against the right "
                     "angle, against the straight angle]; where the measure is not more than a right angle's, the "
                     "comparison with the right angle alone also settles it",
            "check": _compare_measure_check,
        },
        "classify": {
            "words": "the kind the earlier step settles: from a comparison with a right angle, \"<\" acute, \"=\" "
                     "right, \">\" obtuse (the rays not making one line), and a comparison with a straight angle "
                     "too where one is made (\"=\" straight); from a measure, by its size against a right and a "
                     "straight angle's; from rays making one line, straight",
            "run": _classify,
        },
    },
}
