"""Grade 4: angle_whole_from_parts_straight_less's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Every step of its solutions is a step of another skill (the sum, then
the difference), so it has only its result. It takes only equal parts that, with one more part of the same measure,
fill a straight angle. Measures are whole numbers of degrees.
"""


def _takes(parts):
    return bool(parts) and len(set(parts)) == 1 and parts[0] * (len(parts) + 1) == 180


def _result(parts):
    if not _takes(parts):
        raise ValueError("the parts and one more like them don't fill a straight angle")
    return 180 - parts[0]


RULES = {
    "angle_whole_from_parts_straight_less": {
        "result": {
            "words": "the measure of the angle the equal adjacent parts make together: the straight angle (all the "
                     "parts and one more like them) less that one more part",
            "run": _result,
            "takes": _takes,
        },
    },
}
