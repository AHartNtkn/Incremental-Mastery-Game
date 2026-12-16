"""Grade 4: rect_perimeters_difference's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A rectangle is [length, width]; a perimeter is a plain number (the
givens fix its unit). Every step of the skill's solutions uses another skill whole, so it has only "result".
"""


def _difference(rects):
    (l1, w1), (l2, w2) = rects
    return 2 * (l2 + w2) - 2 * (l1 + w1)


RULES = {
    "rect_perimeters_difference": {
        "result": {
            "words": "the second rectangle's perimeter less the first's, each perimeter twice the sum of the "
                     "rectangle's length and width",
            "run": _difference,
        },
    },
}
