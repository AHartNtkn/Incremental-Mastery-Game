"""Grade 4: area_rows_equiv's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The model is {"columns": d, "shaded": n}; the cut model is
{"parts": ..., "shaded": ...}; a fraction is written "a/b" in the parts it counts, not simplified.
"""


def _rows(model, r):
    if r < 1:
        raise ValueError("no rows")
    return {"parts": model["columns"] * r, "shaded": model["shaded"] * r}


RULES = {
    "area_rows_equiv": {
        "result": {
            "words": "the shaded part as a fraction of the smaller pieces the rows make: the shaded pieces over all "
                     "the pieces",
            "run": lambda model, r: "{shaded}/{parts}".format(**_rows(model, r)),
        },
        "rows": {
            "words": "the model cut across into r equal rows: how many equal pieces it then has, and how many of "
                     "them are shaded (each column becomes r pieces)",
            "run": _rows,
        },
    },
}
