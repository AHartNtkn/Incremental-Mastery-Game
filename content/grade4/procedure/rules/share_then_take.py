"""Grade 4: share_then_take's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's method is a step of another skill, so the
skill has only its result: [the total in m of the groups, how many are left over]. A division's [quotient,
remainder] gives the second by its remainder.
"""


def _same(v):
    total, left = v
    return [total, left[1] if isinstance(left, list) else left]


RULES = {
    "share_then_take": {
        "result": {
            "words": "the total shared into n groups with as many as possible in each: m times the size of each "
                     "group, and what is left over, less than n",
            "run": lambda t, n, m: [t // n * m, t % n],
            "same": _same,
        },
    },
}
