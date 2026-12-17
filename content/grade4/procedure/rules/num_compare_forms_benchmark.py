"""Grade 4: num_compare_forms_benchmark's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written as in rules/num_compare_forms.py. The method places
each number against one benchmark number (a whole number) and concludes from the sides they fall on.
"""
import importlib.util as _u
import math
import pathlib as _p

_s = _u.spec_from_file_location("_num_compare_forms_rules", _p.Path(__file__).with_name("num_compare_forms.py"))
_m = _u.module_from_spec(_s)
_s.loader.exec_module(_m)
_num, _cmp, _result, _chain = _m._num, _m._cmp, _m._result, _m._chain


def _takes(x, y):
    """A whole number lies between the two numbers, or equals one of them while the other is on one side of it."""
    a, b = sorted((_num(x), _num(y)))
    return a < b and math.floor(b) >= a and (math.floor(b) > a or b == math.floor(b))


RULES = {
    "num_compare_forms_benchmark": {
        "result": {
            "words": "which number is greater, or that they are equal, whatever way each is written, by placing "
                     "each against a whole number between them: x against y, \"<\", \"=\" or \">\" (or the greater "
                     "number itself)",
            "check": _result,
            "takes": _takes,
        },
        "compare": {
            "words": "the number against the benchmark whole number: \"<\", \"=\" or \">\"",
            "run": _cmp,
        },
        "chain": {
            "words": "the first number against the second, from each one against the benchmark: a number below it "
                     "is less than a number above it",
            "run": _chain,
        },
    },
}
