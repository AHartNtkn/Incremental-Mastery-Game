"""Grade 4: groups_count's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions uses another skill whole (dividing),
so the skill has no own steps: only its result.
"""


def _result(t, x):
    if isinstance(t, bool) or isinstance(x, bool) or not isinstance(t, int) or not isinstance(x, int) or x < 1:
        raise ValueError((t, x))
    if t % x:
        raise ValueError(f"{t} is not made of whole groups of {x}")
    return t // x


RULES = {
    "groups_count": {
        "result": {
            "words": "how many groups of x make t: the whole number that, times x, is t",
            "run": _result,
        },
    },
}
