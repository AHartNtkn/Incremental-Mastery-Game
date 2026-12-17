"""Grade 4: to_decimal_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3. Values as in rules/to_decimal.py, whose helpers this file reuses. The method writes one part of
the fraction's denominator (one tenth or one hundredth) as a decimal, then the numerator's count of that part; so it
takes a fraction, not a mixed number.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_to_decimal_rules", _p.Path(__file__).with_name("to_decimal.py"))
_t = _u.module_from_spec(_s)
_s.loader.exec_module(_t)
_F = _t._F


def _takes(x):
    try:
        _, d = _t._fraction(x)
        _t._places_of_den(d)
    except ValueError:
        return False
    return d > 1


def _unit(x):
    _, d = _t._fraction(x)
    return _t._dec(_F(1, d), _t._places_of_den(d))


def _times_unit(x, unit):
    n, d = _t._fraction(x)
    if _t._val(unit) != _F(1, d):
        raise ValueError("not the fraction's unit")
    return _t._dec(n * _t._val(unit), _t._places(unit))


RULES = {
    "to_decimal_unit": {
        "result": dict(_t.RULES["to_decimal"]["result"], takes=_takes),
        "unit": {
            "words": "one part of the fraction's denominator (one tenth or one hundredth) written as a decimal",
            "run": _unit,
            "same": _t._same_decimal,
        },
        "times_unit": {
            "words": "the fraction written as a decimal from its unit's decimal: the numerator's count of that "
                     "unit, written in the unit's place",
            "run": _times_unit,
            "same": _t._same_decimal,
        },
    },
}
