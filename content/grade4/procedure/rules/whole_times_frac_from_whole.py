"""Grade 4: whole_times_frac_from_whole's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3. Values as in rules/whole_times_frac.py, whose helpers and result rule this file reuses. The method
first finds how much some number m of copies of the fraction make, a whole number (whole_times_frac on m and the
fraction, then whole_as_fraction, both used whole), and then finds the product from it.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_wtf_rules", _p.Path(__file__).with_name("whole_times_frac.py"))
_w = _u.module_from_spec(_s)
_s.loader.exec_module(_w)


def _scale(k, x, m, mx):
    _w._known(x, m, mx)
    return _w._written(_w._value(mx) * _w._whole(k) / _w._whole(m))


SCALE = {
    "words": "the product found from the known product of m copies of the fraction (mx): mx times the whole number, "
             "divided by m; any form equal to it",
    "run": _scale,
    "same": _w._by_value,
}

RULES = {
    "whole_times_frac_from_whole": {
        "result": _w.RESULT,
        "scale": SCALE,
    },
}
