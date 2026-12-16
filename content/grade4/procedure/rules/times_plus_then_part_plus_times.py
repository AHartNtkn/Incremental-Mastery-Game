"""Grade 4: times_plus_then_part_plus_times's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers; a count of units of c is a number.
"""

RULES = {
    "times_plus_then_part_plus_times": {
        "result": {
            "words": "c and e together, where b is k1 times a, c is d more than b and e is k2 times c: "
                     "(k1 × a + d) × (1 + k2)",
            "run": lambda a, k1, d, k2: (k1 * a + d) * (1 + k2),
        },
        "times": {
            "words": "the amount k1 times as large as a: k1 times a",
            "run": lambda a, k1: k1 * a,
        },
        "units": {
            "words": "c as 1 unit and e, k2 times c, as k2 units: how many units of c they make together, 1 + k2",
            "run": lambda k2: 1 + k2,
        },
    },
}
