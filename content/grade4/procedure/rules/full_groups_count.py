"""Grade 4: full_groups_count's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions uses another skill whole (dividing
with a remainder), so the skill has no own steps: only its result. A division with a remainder is written
[quotient, remainder], the way div_fact_remainder writes it; the skill's result is its quotient.
"""


def _check(t, x):
    if isinstance(t, bool) or isinstance(x, bool) or not isinstance(t, int) or not isinstance(x, int) or x < 1:
        raise ValueError((t, x))
    return t // x


RULES = {
    "full_groups_count": {
        "result": {
            "words": "how many full groups of x fit in t before what is left is less than x: the greatest whole "
                     "number that, times x, is at most t",
            "run": _check,
            "same": lambda v: v[0] if isinstance(v, list) else v,
        },
    },
}
