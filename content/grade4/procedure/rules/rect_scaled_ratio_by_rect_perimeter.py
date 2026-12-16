"""Grade 4: rect_scaled_ratio_by_rect_perimeter's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths and perimeters are plain numbers (the givens fix their units);
"how many times" is a plain number.
"""


def _times(k, measure):
    if measure == "area":
        return k * k
    if measure == "perimeter":
        return k
    raise ValueError(f"unknown measure {measure!r}")


def _ratio(first, second, times):
    if times * first != second:
        raise ValueError("the number of times doesn't make the first measure the second")
    return times


RULES = {
    "rect_scaled_ratio_by_rect_perimeter": {
        "result": {
            "words": "how many times the first rectangle's measure the stretched one's is: k times k for the area "
                     "(the length and the width each k times as long), k for the perimeter",
            "run": lambda l, w, k, measure: _times(k, measure),
        },
        "stretch": {
            "words": "a side of the stretched rectangle: k times the first rectangle's side",
            "run": lambda side, k: k * side,
        },
        "ratio": {
            "words": "the first measure, the stretched measure and the number of times the stretch should make it: "
                     "that number, once that many times the first measure is seen to be the stretched one",
            "run": _ratio,
        },
    },
}
