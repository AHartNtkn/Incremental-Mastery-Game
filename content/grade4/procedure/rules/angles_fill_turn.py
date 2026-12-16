"""Grade 4: angles_fill_turn's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Angles are whole numbers of degrees; "no whole number of angles
fills the turn" is written false.
"""


def _fill(d):
    if d <= 0:
        raise ValueError("not an angle")
    return [d] * (360 // d)


def _count(angles):
    return len(angles) if sum(angles) == 360 else False


RULES = {
    "angles_fill_turn": {
        "result": {
            "words": "how many angles of that size exactly fill the full turn around a point: the full turn's 360 "
                     "divided by the size where it divides exactly; false where no whole number does",
            "run": lambda d: 360 // d if d > 0 and 360 % d == 0 else False,
        },
        "fill": {
            "words": "angles of that size laid around a point corner to corner, without overlapping, as many as "
                     "fit: their measures",
            "run": _fill,
        },
        "match": {
            "words": "whether the part of the turn the angles were laid in is the given angle's size",
            "run": lambda d, part: d == part,
        },
        "count": {
            "words": "how many angles were laid, where they fill the full turn with no gap; false where a gap is "
                     "left",
            "run": _count,
        },
    },
}
