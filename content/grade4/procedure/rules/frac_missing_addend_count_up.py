"""Grade 4: frac_missing_addend_count_up's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Values and helpers as in rules/frac_missing_addend.py. The method counts
up from the known addend to the sum in the known addend's unit fraction (a whole sum first written in that unit where
the addend is a fraction).
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_frac_missing_addend_rules", _p.Path(__file__).with_name("frac_missing_addend.py"))
_c = _u.module_from_spec(_s)
_s.loader.exec_module(_c)


RULES = {
    "frac_missing_addend_count_up": {
        "result": _c.RESULT,
        "whole_as_units": {
            "words": "the whole number w written as a fraction with denominator d: w times d over d",
            "run": lambda w, d: _c._frac(_c._val(w), d),
        },
        "missing_count": {
            "words": "how much must be added to a to make s, counted in a's unit fraction: s minus a, written with "
                     "a's denominator (as a mixed number when it is 1 or more)",
            "run": _c._missing_count,
            "same": _c._value,
        },
    },
}
