"""Grade 4: unit_form_difference's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The unit is given ("fifths"), so a count of it is a whole number. The
skill's one step is the whole skill, so the step is checked by the result rule.
"""


def _diff(a, b, unit):
    if b > a:
        raise ValueError("the second count is more than the first")
    return a - b


RULES = {
    "unit_form_difference": {
        "result": {
            "words": "the second count of the unit taken from the first: the difference, as a count of the same unit",
            "run": _diff,
        },
    },
}
