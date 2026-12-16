"""Grade 4: groups_of_size_units's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions uses another skill whole
(converting, dividing with a remainder), so the skill has no own steps: only its result, written [how many groups,
how much is left over in the smaller unit].
"""


def _result(amount, unit, x, to, per):
    for v in (amount, x, per):
        if isinstance(v, bool) or not isinstance(v, int) or v < 0:
            raise ValueError(v)
    if x < 1 or per < 2:
        raise ValueError((x, per))
    return list(divmod(amount * per, x))


RULES = {
    "groups_of_size_units": {
        "result": {
            "words": "the amount changed to the smaller unit (times how many of the smaller make one of the "
                     "larger), then [how many full groups of x it holds, how much is left over in the smaller unit]",
            "run": _result,
        },
    },
}
