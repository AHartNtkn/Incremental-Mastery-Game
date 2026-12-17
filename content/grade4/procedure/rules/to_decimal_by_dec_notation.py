"""Grade 4: to_decimal_by_dec_notation's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3. Values as in rules/to_decimal.py, whose helpers this file reuses. The method takes the whole number
the given holds and the fraction left over apart, writes the fraction as a decimal less than 1 (by to_decimal) and
writes the whole number before its point (dec_notation). Every step is another skill's, so the method has no own
rules beyond its result; it takes only numbers of 1 or more, which have a whole part to take apart.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_to_decimal_rules", _p.Path(__file__).with_name("to_decimal.py"))
_t = _u.module_from_spec(_s)
_s.loader.exec_module(_t)


def _takes(x):
    return _t._val(x) >= 1


RULES = {
    "to_decimal_by_dec_notation": {
        "result": dict(_t.RULES["to_decimal"]["result"], takes=_takes),
    },
}
