"""Grade 4: draw_angle's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens write them: a point is
[x, y]; a ray is [its endpoint, a point it passes through]; an angle drawn is {"rays": [ray, ray]}, the two rays
sharing their endpoint, as the problems' `angle` givens are; a protractor laid down is {"center": point, "zero":
point its 0° line passes through}. A drawn point is only as exact as a drawing, so a measure is read to the nearest
whole degree.
"""
import math


def _is_point(p):
    return (isinstance(p, list) and len(p) == 2
            and all(isinstance(c, (int, float)) and not isinstance(c, bool) for c in p))


def _is_ray(r):
    return isinstance(r, list) and len(r) == 2 and all(map(_is_point, r)) and r[0] != r[1]


def _turn(center, p, q):
    """Degrees turned counterclockwise about center from the direction of p to the direction of q, 0 to 360."""
    a = math.atan2(p[1] - center[1], p[0] - center[0])
    b = math.atan2(q[1] - center[1], q[0] - center[0])
    return math.degrees(b - a) % 360


def _measures(center, p, q, d):
    """Whether the angle at center between the directions of p and q measures d degrees (to the nearest degree):
    either way round up to a straight angle, counterclockwise from p beyond it."""
    t = _turn(center, p, q)
    if d <= 180:
        return round(min(t, 360 - t)) == d
    return round(t) == d


def _angle_of(result):
    if not (isinstance(result, dict) and set(result) == {"rays"} and len(result["rays"]) == 2):
        return None
    r1, r2 = result["rays"]
    if not (_is_ray(r1) and _is_ray(r2)) or r1[0] != r2[0]:
        return None
    return r1, r2


def _result(result, d):
    a = _angle_of(result)
    return a is not None and _measures(a[0][0], a[0][1], a[1][1], d)


def _mark(result, protractor, d):
    return (_is_point(result) and result != protractor["center"]
            and _measures(protractor["center"], protractor["zero"], result, d))


def _fold(result, whole):
    a = _angle_of(result)
    return a is not None and whole % 2 == 0 and _measures(a[0][0], a[0][1], a[1][1], whole // 2)


def _right_template(result, ray):
    a = _angle_of(result)
    return a is not None and a[0] == ray and _measures(ray[0], ray[1], a[1][1], 90)


RULES = {
    "draw_angle": {
        "result": {
            "words": "two rays from one endpoint making an angle of d degrees (either way round up to a straight "
                     "angle; counterclockwise from the first ray beyond it); any such pair",
            "check": _result,
        },
        "first_ray": {
            "words": "a ray, anywhere: an endpoint and a point it passes through",
            "check": lambda result, d: _is_ray(result),
        },
        "place": {
            "words": "the protractor laid on the ray: its center on the ray's endpoint and its 0° line along the ray",
            "run": lambda ray: {"center": ray[0], "zero": ray[1]},
        },
        "mark": {
            "words": "a point on the protractor's mark for the given number of degrees, counted up from its 0° line "
                     "(on either side)",
            "check": _mark,
        },
        "through_mark": {
            "words": "the angle made by the ray and a second ray from its endpoint through the marked point",
            "run": lambda ray, mark: {"rays": [ray, [ray[0], mark]]},
        },
        "double": {
            "words": "the angle to fold in half: twice the angle wanted",
            "run": lambda d: 2 * d,
        },
        "fold": {
            "words": "an angle folded in half, one ray on its first side: the fold is a second ray from the same "
                     "endpoint, making half the folded angle with the first",
            "check": _fold,
        },
        "right_template": {
            "words": "a right angle template's corner on the ray's endpoint and one side along the ray: the angle "
                     "made by the ray and a second ray along the template's other side, a right angle",
            "check": _right_template,
        },
    },
}
