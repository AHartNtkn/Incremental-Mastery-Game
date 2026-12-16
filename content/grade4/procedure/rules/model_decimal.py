"""Grade 4: model_decimal's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A model is a record of how many wholes it shows, how many equal parts
each whole is cut into, and how many parts in all are shaded; a fraction is written "n/d" and a decimal as written
("0.36"), with one place for tenths and two for hundredths.
"""
from fractions import Fraction as _F

_PLACES = {10: 1, 100: 2}


def _decimal(model):
    parts, shaded = model["parts"], model["shaded"]
    if parts not in _PLACES:
        raise ValueError("a decimal model is cut into tenths or hundredths")
    w, r = divmod(shaded, parts)
    return f"{w}.{r:0{_PLACES[parts]}d}"


def _unit(parts):
    if isinstance(parts, bool) or not isinstance(parts, int) or parts < 1:
        raise ValueError(parts)
    return f"1/{parts}"


def _count(unit, shaded):
    n, d = (int(x) for x in str(unit).split("/"))
    return f"{shaded * n}/{d}"


RULES = {
    "model_decimal": {
        "result": {
            "words": "the shaded parts as a decimal: the number of shaded parts over the number of parts in one "
                     "whole, written with one decimal place for tenths and two for hundredths",
            "run": _decimal,
        },
        "unit": {
            "words": "what one part is: one over the number of equal parts a whole is cut into",
            "run": _unit,
        },
        "count": {
            "words": "the shaded amount as a fraction: the number of shaded parts times what one part is, over the "
                     "same denominator",
            "run": _count,
        },
    },
}
