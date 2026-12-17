"""Grade 4: area_rows_equiv_scale's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The model is {"columns": d, "shaded": n}; a fraction is written "a/b" in
the smaller pieces, not simplified. Its one step is a step of another skill (an equal fraction by multiplying the
numerator and denominator by one number), so it has only its result.
"""


def _result(model, r):
    c, s = model["columns"], model["shaded"]
    if isinstance(r, bool) or not isinstance(r, int) or r < 1 or c < 1:
        raise ValueError((model, r))
    return f"{s * r}/{c * r}"


RULES = {
    "area_rows_equiv_scale": {
        "result": {
            "words": "the shaded part as a fraction of the smaller pieces the rows make: the shaded columns over all "
                     "the columns, numerator and denominator each multiplied by the number of rows",
            "run": _result,
        },
    },
}
