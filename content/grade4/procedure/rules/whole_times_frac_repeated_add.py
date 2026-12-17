"""Grade 4: whole_times_frac_repeated_add's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3. Values as in rules/whole_times_frac.py, whose helpers and result rule this file reuses. The method
writes the product as the fraction added to itself as many times as the whole number says; adding those copies is
frac_add_like, used whole.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_wtf_rules", _p.Path(__file__).with_name("whole_times_frac.py"))
_w = _u.module_from_spec(_s)
_s.loader.exec_module(_w)


def _repeat(k, x, order=None):
    _w._parts(x)
    return [x] * _w._whole(k)


RULES = {
    "whole_times_frac_repeated_add": {
        "result": _w.RESULT,
        "repeat": {
            "words": "the product written as a sum: the fraction added to itself as many times as the whole number "
                     "says",
            "run": _repeat,
        },
    },
}
