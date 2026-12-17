"""Grade 4: times_as_many_then_less_total_units's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers. A step that writes the three amounts as
units of the first gives what the later steps work on: [the counts of units to add, the amount to take away].
"""

RULES = {
    "times_as_many_then_less_total_units": {
        "result": {
            "words": "a, b and c together, where b is k times a and c is d less than b: the units added, 1 + k + k, "
                     "times a, less d",
            "run": lambda a, k, d: (1 + 2 * k) * a - d,
        },
        "as_units": {
            "words": "a as 1 unit, b as k units and c as k units less d: the counts of units to add, [1, k, k], and "
                     "the amount to take away, d",
            "run": lambda a, k, d: [[1, k, k], d],
            "same": lambda v: [sorted(v[0]), v[1]],
        },
    },
}
