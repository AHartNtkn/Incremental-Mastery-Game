"""Grade 4: same_decimal_more's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A decimal is written as written ("0.7"); a count of one place-value unit
is a record keyed by the unit's value, {"0.1": 7}; a comparison is "<", "=" or ">", read as the first thing compared
against the second. The question is how the same decimal of one whole can be more than of another, and the answer is
how the first whole compares against the second.
"""
import re as _re


def _as_units(x):
    """The decimal as a count of its smallest place's unit."""
    m = _re.fullmatch(r"\s*(\d*)\.(\d+)\s*", str(x))
    if not m:
        raise ValueError(x)
    unit = "0." + "0" * (len(m[2]) - 1) + "1"
    return {unit: int((m[1] or "0") + m[2])}


def _more_possible(x):
    count, = _as_units(x).values()
    if count == 0:
        raise ValueError("0 of any whole is 0: it can't be more of one than of another")
    return ">"


def _unit_compare(counts):
    (_, count), = counts.items()
    if count < 1:
        raise ValueError(counts)
    return ">"


def _conclude(unit_compare, x):
    _as_units(x)
    if unit_compare != ">":
        raise ValueError(unit_compare)
    return ">"


RULES = {
    "same_decimal_more": {
        "result": {
            "words": "the first whole compared against the second: the decimal of the first is more only if the first "
                     "whole is larger",
            "run": _more_possible,
        },
        "as_units": {
            "words": "the decimal as a count of the unit of its smallest place",
            "run": _as_units,
        },
        "unit_compare": {
            "words": "with the first whole taken larger than the second: one of that unit of the first whole compared "
                     "against one of the second, the first's being larger",
            "run": _unit_compare,
        },
        "conclude": {
            "words": "the decimal's count of that unit of the first whole compared against the same count of the "
                     "second, each unit of the first being larger: larger, because the first whole is larger",
            "run": _conclude,
        },
    },
}
