"""Grade 4: times_as_many_then_less_total's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers. This method works out b, then c, then adds the
three; times_as_many_then_less_total_units writes them as units of a.
"""

RULES = {
    "times_as_many_then_less_total": {
        "result": {
            "words": "a, b and c together, where b is k times a and c is d less than b: k times a, less d, and the "
                     "three added, a + k × a + (k × a − d)",
            "run": lambda a, k, d: a + k * a + (k * a - d),
        },
    },
}
