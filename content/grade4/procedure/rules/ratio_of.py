"""Grade 4: ratio_of's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The skill's one step is the skill itself, so it has no rule but
"result".
"""


def _ratio(a, b):
    if b <= 0 or a % b:
        raise ValueError("a is not a whole number of times b")
    return a // b


RULES = {
    "ratio_of": {
        "result": {
            "words": "how many times b the whole number a is: the number that b is multiplied by to make a",
            "run": _ratio,
        },
    },
}
