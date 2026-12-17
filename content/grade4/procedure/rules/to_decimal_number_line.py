"""Grade 4: to_decimal_number_line's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3. Values as in rules/to_decimal.py, whose helpers this file reuses. The method labels a number line
from 0 to 1, cut into as many equal parts as the fraction's denominator, in decimals, and reads the mark as many
parts from 0 as the numerator; so it takes only a fraction (not a mixed number) of at most 1.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_to_decimal_rules", _p.Path(__file__).with_name("to_decimal.py"))
_t = _u.module_from_spec(_s)
_s.loader.exec_module(_t)
_F = _t._F


def _takes(x):
    try:
        n, d = _t._fraction(x)
        _t._places_of_den(d)
    except ValueError:
        return False
    return 1 <= n <= d


def _marks(x):
    _, d = _t._fraction(x)
    p = _t._places_of_den(d)
    return [_t._dec(_F(k, d), p) for k in range(1, d + 1)]


def _read_mark(x, marks):
    n, d = _t._fraction(x)
    if len(marks) != d or not 1 <= n <= d:
        raise ValueError("marks")
    return marks[n - 1]


RULES = {
    "to_decimal_number_line": {
        "result": dict(_t.RULES["to_decimal"]["result"], takes=_takes),
        "marks": {
            "words": "the labels of a number line from 0 to 1 cut into as many equal parts as the fraction's "
                     "denominator: each mark, counting on by one part, written as a decimal",
            "run": _marks,
            "same": lambda v: [_t._same_decimal(m) for m in v],
        },
        "read_mark": {
            "words": "the label of the mark as many parts from 0 as the fraction's numerator",
            "run": _read_mark,
            "same": _t._same_decimal,
        },
    },
}
