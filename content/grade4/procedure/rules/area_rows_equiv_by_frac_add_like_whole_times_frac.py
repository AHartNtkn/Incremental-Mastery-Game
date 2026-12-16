"""Grade 4: area_rows_equiv_by_frac_add_like_whole_times_frac's step rules (P step 3, "Each step's rule"; format and
checker in procedure/rules.py).

Written by job 3 from the divided solutions. The model is {"columns": d, "shaded": n}: a rectangle cut into d equal
columns, n of them shaded. Cut into rows it is {"parts": ..., "shaded": ...}. A fraction is written "n/d"; the skill
asks for it in the smaller pieces, so "2/10" and "1/5" are not the same answer.
"""


def _cut(model, r):
    c, s = model["columns"], model["shaded"]
    if isinstance(r, bool) or not isinstance(r, int) or r < 1 or not 0 <= s <= c or c < 1:
        raise ValueError((model, r))
    return {"parts": c * r, "shaded": s * r}


def _result(model, r):
    m = _cut(model, r)
    f = f"{m['shaded']}/{m['parts']}"
    return [f, f, f]


RULES = {
    "area_rows_equiv_by_frac_add_like_whole_times_frac": {
        "result": {
            "words": "the shaded part as a fraction of the smaller pieces the rows make, three times: as the equal "
                     "fraction, as the sum of its unit fractions added, and as the whole number times the unit "
                     "fraction multiplied (each the shaded columns times the rows, over the columns times the rows)",
            "run": _result,
        },
        "cut_rows": {
            "words": "the rectangle cut across into the given number of equal rows: the number of equal parts (the "
                     "columns times the rows) and how many of them are shaded (the shaded columns times the rows)",
            "run": _cut,
        },
    },
}
