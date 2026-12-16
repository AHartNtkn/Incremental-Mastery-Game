"""Grade 4: same_fraction_different_wholes's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d"; the two wholes are named in a list, as
the problems name them ("larger", "smaller"); a comparison is "<", "=" or ">", read as the first thing compared
against the second; whether something holds is true or false.
"""
import re as _re

_SIZE = {"smaller": 0, "same": 1, "larger": 2}


def _numerator(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(x)
    return int(m[1])


def _unit_compare(wholes):
    a, b = (_SIZE[w] for w in wholes)
    return "<" if a < b else "=" if a == b else ">"


def _same_amount(unit_compare, x):
    if unit_compare not in ("<", "=", ">"):
        raise ValueError(unit_compare)
    return unit_compare == "=" or _numerator(x) == 0


RULES = {
    "same_fraction_different_wholes": {
        "result": {
            "words": "true if that fraction of the first whole is the same amount as of the second: only where the "
                     "wholes are the same size, or the fraction is 0; else false",
            "run": lambda x, wholes: _same_amount(_unit_compare(wholes), x),
        },
        "unit_compare": {
            "words": "one equal part of the first whole compared against one equal part of the second, as many parts "
                     "in each: the larger whole's part is the larger",
            "run": _unit_compare,
        },
        "same_amount": {
            "words": "true if as many of the parts of each whole as the fraction's numerator are the same amount: "
                     "only where one part of each is the same amount, or the numerator is 0; else false",
            "run": _same_amount,
        },
    },
}
