"""Grade 4: crossing_lines_angles's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Measures are whole numbers of degrees. Every step of its solutions is a
step of another skill, so it has only "result".
"""


def _others(d):
    if not 0 < d < 180:
        raise ValueError("not an angle two crossing lines make")
    return [180 - d, d, 180 - d]


RULES = {
    "crossing_lines_angles": {
        "result": {
            "words": "the other three angles' measures, in any order: the two next to the known angle each make a "
                     "straight angle with it (180 minus it), and the one across from it equals it",
            "run": _others,
            "same": sorted,
        },
    },
}
