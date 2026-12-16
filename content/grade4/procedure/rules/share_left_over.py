"""Grade 4: share_left_over's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's method is a step of another skill, so the
skill has only its result. A division's [quotient, remainder] answers it by its remainder.
"""

RULES = {
    "share_left_over": {
        "result": {
            "words": "how many are left over when the total is shared into the groups with as many as possible in "
                     "each: the total less the greatest multiple of the number of groups that is not more than it",
            "run": lambda t, k: t % k,
            "same": lambda v: v[1] if isinstance(v, list) else v,
        },
    },
}
