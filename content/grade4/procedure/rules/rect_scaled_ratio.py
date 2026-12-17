"""Grade 4: rect_scaled_ratio's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Lengths, perimeters and areas are plain numbers (the givens fix their
units); "how many times" is a plain number. The first and the stretched rectangle's measures are found by
rect_area_lw or rect_perimeter, so they have no rule here.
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
    "rect_scaled_ratio": {
        "result": {
            "words": "how many times the first rectangle's measure the stretched one's is: k times k for the area "
                     "(the length and the width each k times as long), k for the perimeter",
            "run": lambda l, w, k, measure: _times(k, measure),
        },
        "stretch": {
            "words": "a side of the stretched rectangle: k times the first rectangle's side",
            "run": lambda side, k: k * side,
        },
        "area_times": {
            "words": "how many times as large the area grows when the length and the width are each k times as "
                     "long: k times k",
            "run": lambda k: k * k,
        },
        "ratio": {
            "words": "the first measure, the stretched measure and the number of times the stretch should make it: "
                     "that number, once that many times the first measure is seen to be the stretched one",
            "run": _ratio,
        },
    },
}
