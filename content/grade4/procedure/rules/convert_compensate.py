"""Grade 4: convert_compensate's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3. Values as in rules/convert.py, whose helpers and shared rules this file reuses: a mixed number is
taken as the next whole number above it less a fraction, each converted, and the second taken from the first.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_convert_rules", _p.Path(__file__).with_name("convert.py"))
_c = _u.module_from_spec(_s)
_s.loader.exec_module(_c)


def _takes(q, unit=None, to=None):
    v = _c._val(q)
    return v.denominator != 1 and v > 1


RULES = {
    "convert_compensate": {
        "result": dict(_c.RESULT, takes=_takes),
        "split_up": {
            "words": "a mixed number q of the larger unit: the next whole number above it and what must be taken "
                     "from that whole number to leave q, in that order",
            "run": _c._split_up,
        },
        "multiple": _c.MULTIPLE,
        "part": _c.PART,
    },
}
