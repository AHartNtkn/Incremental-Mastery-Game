"""Grade 4: equal_amounts_among's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A table is a record of labelled amounts, each a whole number, a
fraction "n/d", a mixed number "w n/d" or a decimal "4.50", as the problems write them; the labels found are a
list, in any order.
"""
import re as _re
from fractions import Fraction as _F


def _val(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip().replace(",", "")
    m = _re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    return _F(s)


def _equal_labels(table):
    vals = {k: _val(v) for k, v in table.items()}
    return sorted(k for k, v in vals.items() if sum(1 for w in vals.values() if w == v) > 1)


RULES = {
    "equal_amounts_among": {
        "result": {
            "words": "every label whose amount has the same value as some other label's amount, each listed once",
            "run": _equal_labels,
            "same": lambda v: sorted(v),
        },
        "pick": {
            "words": "with amounts written in different forms shown equal (one fraction scaled to another's units), "
                     "every label whose amount has the same value as some other label's amount, each listed once",
            "run": _equal_labels,
            "same": lambda v: sorted(v),
        },
    },
}
