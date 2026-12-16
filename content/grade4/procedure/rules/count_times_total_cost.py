"""Grade 4: count_times_total_cost's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Its steps are all steps of other skills or of the base, so it has only
"result".
"""

RULES = {
    "count_times_total_cost": {
        "result": {
            "words": "the cost of both counts together: the price times the first count, plus the price times the "
                     "second count, which is k times the first",
            "run": lambda p, n, k: p * n + p * (k * n),
        },
    },
}
