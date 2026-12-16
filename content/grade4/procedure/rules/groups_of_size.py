"""Grade 4: groups_of_size's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions is in the base or uses another skill
whole (dividing with a remainder), so the skill has no own steps: only its result, written [how many groups, how
many are left over].
"""


def _result(t, x):
    if isinstance(t, bool) or isinstance(x, bool) or not isinstance(t, int) or not isinstance(x, int) or x < 1:
        raise ValueError((t, x))
    return [t // x, t % x]


RULES = {
    "groups_of_size": {
        "result": {
            "words": "[how many full groups of x fit in t, how many are left over]: the greatest whole number that, "
                     "times x, is at most t, and t less that many x's",
            "run": _result,
        },
    },
}
