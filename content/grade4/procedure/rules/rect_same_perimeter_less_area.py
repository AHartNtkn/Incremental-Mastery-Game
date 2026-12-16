"""Grade 4: rect_same_perimeter_less_area's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A rectangle is [length, width]; lengths and areas are plain numbers.
"""


def _ok(result, r1, r2):
    """Any rectangle with r1's perimeter and less area than r2 is right."""
    if not (isinstance(result, list) and len(result) == 2 and all(isinstance(x, int) and x > 0 for x in result)):
        return False
    l, w = result
    return 2 * (l + w) == 2 * (r1[0] + r1[1]) and l * w < r2[0] * r2[1]


RULES = {
    "rect_same_perimeter_less_area": {
        "result": {
            "words": "any rectangle, [length, width] in whole numbers, whose perimeter is the first rectangle's and "
                     "whose area is less than the second rectangle's",
            "check": _ok,
        },
        "area": {
            "words": "a rectangle's area from its length and width: length times width",
            "run": lambda r: r[0] * r[1],
        },
    },
}
