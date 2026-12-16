"""Grade 4: share_of_groups's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's method is a step of another skill, so the
skill has only its result. A division's [quotient, remainder] answers it by its quotient.
"""

RULES = {
    "share_of_groups": {
        "result": {
            "words": "how many each gets when g groups of x are shared equally among k: the whole-number quotient of "
                     "g times x divided by k",
            "run": lambda g, x, k: g * x // k,
            "same": lambda v: v[0] if isinstance(v, list) else v,
        },
    },
}
