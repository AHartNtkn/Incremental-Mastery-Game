"""Grade 4: labelled_differ_by's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A table is a record from each name to its amount, as the problems'
givens write it ("2 5/8"); an amount is a whole number, a fraction "5/8" or a mixed number "1 5/8"; names are
strings, and the names found are a list of them (empty where there is none).
"""
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value as the problems write it: 12, "1,000", "4.50", "3/4" or "1 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _num_same(v):
    return str(_val(v))


def _target(x, d, direction):
    x, d = _val(x), _val(d)
    if direction == "more":
        return x + d
    if direction == "less":
        return x - d
    raise ValueError(f"not a direction: {direction!r}")


def _mixed(q):
    w = q.numerator // q.denominator
    f = q - w
    if f == 0:
        return w
    return f"{f.numerator}/{f.denominator}" if w == 0 else f"{w} {f.numerator}/{f.denominator}"


def _find(table, target):
    t = _val(target)
    return sorted(k for k, v in table.items() if _val(v) == t)


RULES = {
    "labelled_differ_by": {
        "result": {
            "words": "every name in the table whose amount is the named one's amount plus the difference (where more "
                     "is meant) or minus it (where less is meant), each listed once; none where no amount is that",
            "run": lambda table, label, d, direction: _find(table, _target(table[label], d, direction)),
            "same": lambda v: sorted(v),
        },
        "target": {
            "words": "the amount that differs from an amount x by d in the direction meant: x plus d where more is "
                     "meant, x minus d where less is meant, in any form equal to it",
            "run": lambda x, d, direction: _mixed(_target(x, d, direction)),
            "same": _num_same,
        },
        "find": {
            "words": "every name in the table whose amount equals the target amount (in any form equal to it), each "
                     "listed once; none where no amount does",
            "run": _find,
            "same": lambda v: sorted(v),
        },
    },
}
