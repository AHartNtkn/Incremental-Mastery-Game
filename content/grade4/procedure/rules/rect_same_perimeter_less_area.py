"""Grade 4: rect_same_perimeter_less_area's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A rectangle is [length, width]; lengths and areas are plain numbers.
The skill's method is guess and check: a rectangle with the perimeter is guessed, its area found, and the guess kept
where that area is less than the area to beat.
"""


def _ok(result, r1, r2):
    """Any rectangle with r1's perimeter and less area than r2 is right."""
    if not (isinstance(result, list) and len(result) == 2 and all(isinstance(x, int) and x > 0 for x in result)):
        return False
    l, w = result
    return 2 * (l + w) == 2 * (r1[0] + r1[1]) and l * w < r2[0] * r2[1]


def _guess_ok(result, p):
    """Any rectangle with whole sides and perimeter p."""
    return (isinstance(result, list) and len(result) == 2 and all(isinstance(x, int) and x > 0 for x in result)
            and 2 * (result[0] + result[1]) == p)


def _keep(rect, area, limit):
    if not area < limit:
        raise ValueError("the guess's area is not less: guess again")
    return rect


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
        "guess": {
            "words": "a perimeter: any rectangle with whole-number sides and that perimeter, [length, width] (the "
                     "length and width adding to half the perimeter)",
            "check": _guess_ok,
        },
        "keep": {
            "words": "a guessed rectangle, its area and the area to beat: the rectangle, where its area is less "
                     "(otherwise there is none yet, and another is guessed)",
            "run": _keep,
        },
    },
}
