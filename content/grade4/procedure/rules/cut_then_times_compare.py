"""Grade 4: cut_then_times_compare's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths are whole numbers in one unit. Every step of its solutions is a
step of another skill, so it has only "result".
"""


def _longer(L, c, k):
    left = L - c
    if k < 1 or left < 0 or left % k:
        raise ValueError("what is left isn't k times a whole length")
    return L - left // k


RULES = {
    "cut_then_times_compare": {
        "result": {
            "words": "how much longer L is than the second length: what is left after cutting c off L, divided by k, "
                     "is the second length, taken away from L",
            "run": _longer,
        },
    },
}
