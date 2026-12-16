"""Grade 4: non_triangle_points's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Points are a record of each point's name and place [x, y]. Three points
are a list of their names; the segment they make when joined is the list of its two end points' names.
"""


def _collinear(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) == 0


def _three_on_a_line(result, points):
    return (isinstance(result, list) and len(set(result)) == 3 and len(result) == 3
            and all(r in points for r in result) and _collinear(*(points[r] for r in result)))


def _ends(names, points):
    """The two of three points on one line that the third lies between."""
    for i in range(3):
        a, b = [names[j] for j in range(3) if j != i]
        m, p, q = points[names[i]], points[a], points[b]
        if min(p[0], q[0]) <= m[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= m[1] <= max(p[1], q[1]):
            return sorted([a, b])
    raise ValueError(names)


def _joined(points):
    names = list(points)
    if len(names) != 3 or not _collinear(*points.values()):
        raise ValueError(points)
    return [sorted(names), _ends(names, points)]


def _same(v):
    return [sorted(v[0]), sorted(v[1])]


def _result(result, points):
    if not (isinstance(result, list) and len(result) == 2 and isinstance(result[0], list)):
        return False
    names = result[0]
    return _three_on_a_line(names, points) and sorted(result[1]) == _ends(names, points)


RULES = {
    "non_triangle_points": {
        "result": {
            "words": "three of the points that make no triangle, and why: three points on one line, and the single "
                     "segment they make when joined, from one outer point to the other",
            "check": _result,
        },
        "collinear": {
            "words": "three of the points that lie on one line",
            "check": _three_on_a_line,
        },
        "joined": {
            "words": "three points on one line, joined by segments: the three points and the one segment they make, "
                     "which joins the two outer points and passes through the third",
            "run": _joined,
            "same": _same,
        },
    },
}
