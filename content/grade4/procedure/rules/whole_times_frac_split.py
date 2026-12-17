"""Grade 4: whole_times_frac_split's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3. Values as in rules/whole_times_frac.py, whose helpers and result rule this file reuses. Like
whole_times_frac_from_whole, the method first finds the whole number that some m copies of the fraction make; then
it splits the whole number into those m and the rest, finds the rest's product from the known one, and writes the
two parts as a mixed number (mixed_notation, used whole). It works only where the whole number is more than the
fewest copies of the fraction that make a whole number.
"""
import importlib.util as _u
import pathlib as _p
from math import gcd as _gcd

_s = _u.spec_from_file_location("_wtf_rules", _p.Path(__file__).with_name("whole_times_frac.py"))
_w = _u.module_from_spec(_s)
_s.loader.exec_module(_w)
_s2 = _u.spec_from_file_location("_wtf_whole_rules", _p.Path(__file__).with_name("whole_times_frac_from_whole.py"))
_f = _u.module_from_spec(_s2)
_s2.loader.exec_module(_f)


def _split(k, x, m, mx):
    _w._known(x, m, mx)
    k, m = _w._whole(k), _w._whole(m)
    if not 0 < m < k:
        raise ValueError(m)
    return [mx, [k - m, x]]


def _takes(k, x, order=None, within=None):
    a, b = _w._parts(x)
    return a > 0 and _w._whole(k) > b // _gcd(a, b)


RULES = {
    "whole_times_frac_split": {
        "result": dict(_w.RESULT, takes=_takes),
        "split": {
            "words": "the whole number split into a part m whose product with the fraction is already known (mx) and "
                     "the rest: the product written as mx plus the rest times the fraction, the list [mx, [rest, "
                     "fraction]]",
            "run": _split,
            "same": _w._split_same,
        },
        "scale": _f.SCALE,
    },
}
