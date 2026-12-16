"""Grade 4: all_segments' step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A segment is written as the list of its two endpoints' labels, in
either order.
"""


def _pairs(points):
    return [[points[i], points[j]] for i in range(len(points)) for j in range(i + 1, len(points))]


def _segment_set(v):
    return sorted({tuple(sorted(p)) for p in v})


RULES = {
    "all_segments": {
        "result": {
            "words": "every segment whose endpoints are two of the points, each once, in any order (a segment's "
                     "endpoints in either order)",
            "run": _pairs,
            "same": _segment_set,
        },
        "pairs": {
            "words": "every pair of two different points, each pair once, in any order (a pair's points in either "
                     "order)",
            "run": _pairs,
            "same": _segment_set,
        },
        "draw": {
            "words": "the segment joining the pair's two points (its endpoints in either order)",
            "run": lambda pair: list(pair),
            "same": lambda v: sorted(v),
        },
    },
}
