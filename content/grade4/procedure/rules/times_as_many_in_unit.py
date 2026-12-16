"""Grade 4: times_as_many_in_unit's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers; the answer is a plain number of the smaller
unit, which a given names. Every step of the skill's solutions is in the base or a step of product, so the skill has
only its result.
"""

RULES = {
    "times_as_many_in_unit": {
        "result": {
            "words": "k times the amount, in the smaller unit: k times a, times how many of the smaller unit make one "
                     "of the amount's unit",
            "run": lambda a, k, per, unit=None, to=None: k * a * per,
        },
    },
}
