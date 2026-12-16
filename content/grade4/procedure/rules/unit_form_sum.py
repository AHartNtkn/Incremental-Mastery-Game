"""Grade 4: unit_form_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The unit is given ("fifths"), so a count of it is a whole number. The
skill's one step is the whole skill, so the step is checked by the result rule.
"""

RULES = {
    "unit_form_sum": {
        "result": {
            "words": "the two counts of the unit added: the sum, as a count of the same unit",
            "run": lambda a, b, unit: a + b,
        },
    },
}
