"""Grade 4: convert_unit_fraction's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3. Values as in rules/convert.py, whose helpers and shared rules this file reuses: the amount's
fraction is worked out as one part of the larger unit (how many of the smaller make one, divided by the
denominator), then the numerator's count of such parts.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_convert_rules", _p.Path(__file__).with_name("convert.py"))
_c = _u.module_from_spec(_s)
_s.loader.exec_module(_c)


def _takes(q, unit=None, to=None):
    return _c._val(q).denominator != 1


RULES = {
    "convert_unit_fraction": {
        "result": dict(_c.RESULT, takes=_takes),
        "split": _c.SPLIT,
        "multiple": _c.MULTIPLE,
        "part": _c.PART,
        "share": {
            "words": "an amount q that is an equal share of a known amount of the same unit, and what the known "
                     "amount is in the smaller unit: the two numbers to divide, what the known amount is in the "
                     "smaller unit and how many shares of size q make it, in that order",
            "run": lambda q, of, worth: [worth, _c._whole(_c._val(of) / _c._val(q))],
        },
        "divide": {
            "words": "two numbers to divide, the amount and the number of equal shares: the size of one share",
            "run": lambda a, b: _c._out(_c._val(a) / _c._val(b)),
            "same": _c._num_same,
        },
        "count_parts": {
            "words": "a fraction q of the larger unit, and what one part of it (one over its denominator) is in the "
                     "smaller unit: q's numerator times that part",
            "run": lambda q, part: _c._out(int(str(q).split("/")[0]) * _c._val(part)),
            "same": _c._num_same,
        },
    },
}
