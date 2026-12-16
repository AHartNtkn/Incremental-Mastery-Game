"""Grade 4: share_equally_by_unit_times_digit's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's method is a step of another skill or of the
base, so the skill has only its result: [size of each group, how many are left over], a size alone meaning none is
left over.
"""

RULES = {
    "share_equally_by_unit_times_digit": {
        "result": {
            "words": "the total shared into the groups as equally as possible: the whole-number size of each group, "
                     "the greatest that the groups can all have, and what is left over, less than the number of groups",
            "run": lambda t, k: [t // k, t % k],
            "same": lambda v: v if isinstance(v, list) else [v, 0],
        },
    },
}
