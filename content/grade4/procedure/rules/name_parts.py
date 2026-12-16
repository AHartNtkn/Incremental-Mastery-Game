"""Grade 4: name_parts's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Corners are named by letters, in order round the polygon; a side is
named by its two corner letters ("AB", in either order), an angle by three letters with its corner in the middle
("∠ABC", the outer two in either order) or by its corner letter ("∠B").
"""


def _sides(vertices):
    n = len(vertices)
    return [vertices[i] + vertices[(i + 1) % n] for i in range(n)]


def _side_key(s):
    return "".join(sorted(s))


def _sides_check(result, vertices):
    want = {_side_key(s) for s in _sides(vertices)}
    return (isinstance(result, list) and len(result) == len(want)
            and {_side_key(s) for s in result} == want)


def _corner_of(angle, sides):
    """The corner an angle's name names, where it is an angle between two of the sides; else None."""
    a = angle.lstrip("∠").strip()
    keys = {_side_key(s) for s in sides}
    if len(a) == 1:
        return a if sum(a in s for s in keys) == 2 else None
    if len(a) == 3 and _side_key(a[:2]) in keys and _side_key(a[1:]) in keys and a[0] != a[2]:
        return a[1]
    return None


def _angles_check(result, sides, vertices=None):
    corners = {c for s in sides for c in s}
    if not isinstance(result, list) or len(result) != len(corners):
        return False
    got = [_corner_of(a, sides) for a in result]
    return None not in got and set(got) == corners


def _result(result, vertices, polygon=None):
    return (isinstance(result, list) and len(result) == 2 and _sides_check(result[0], vertices)
            and _angles_check(result[1], _sides(vertices)))


RULES = {
    "name_parts": {
        "result": {
            "words": "the name of each side of the polygon and of each angle at its corners",
            "check": _result,
        },
        "sides": {
            "words": "each side named by the two corners it joins: every pair of corners next to each other round "
                     "the polygon, each side once",
            "check": _sides_check,
        },
        "angles": {
            "words": "each angle inside the polygon named by its corner, where two sides meet: the corner's letter "
                     "in the middle and the far ends of the two sides on either side of it (or the corner's letter "
                     "alone), each corner once",
            "check": _angles_check,
        },
    },
}
