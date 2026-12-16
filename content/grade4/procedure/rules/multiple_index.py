"""Grade 4: multiple_index's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The multiples are a list of whole numbers, counted from the number
itself.
"""


def _position(multiples, v):
    ms = sorted(set(multiples))
    if ms[0] == 0:
        ms = ms[1:]
    return ms.index(v) + 1


def _index(b, v):
    if v % b:
        raise ValueError((b, v))
    return v // b


RULES = {
    "multiple_index": {
        "result": {
            "words": "which multiple of b the number v is: the whole number that b must be multiplied by to give v",
            "run": _index,
        },
        "position": {
            "words": "the multiple's place in the list of multiples counted up from the number itself (the number "
                     "itself is the 1st)",
            "run": _position,
        },
    },
}
