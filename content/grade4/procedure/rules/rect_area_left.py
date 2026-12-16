"""Grade 4: rect_area_left's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Lengths and areas are plain numbers, in the unit the problem fixes and
its square. A step that sets up a product gives the two numbers to multiply.
"""
import json as _json


def _key(v):
    return _json.dumps(v, sort_keys=True)


def _left(w, k, inner):
    a, b = inner
    return k * w * w - a * b


RULES = {
    "rect_area_left": {
        "result": {
            "words": "the area of the larger rectangle (its width w, its length k times w) less the area of the "
                     "smaller one (its length times its width)",
            "run": _left,
        },
        "factors": {
            "words": "a rectangle's area as a product, set up: its length and its width, the two numbers to "
                     "multiply, in either order",
            "run": lambda l, w: [l, w],
            "same": lambda v: sorted(v, key=_key),
        },
    },
}
