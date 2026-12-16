"""Grade 4: nl_read's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number line is {"ticks": how many marks, "labels": {mark's place,
counted from 0: the number written there}, "point": the place of the marked point}; a number is a whole number, a
fraction "4/6" or a mixed number "1 2/6".
"""
import re
from fractions import Fraction as _F


def _num(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip().replace(",", "")
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    return _F(s)


def _part_and_start(line):
    (i0, v0), (i1, v1) = sorted((int(i), _num(v)) for i, v in line["labels"].items())[:2]
    part = (v1 - v0) / (i1 - i0)
    return part, v0 - i0 * part


def _write(q):
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _at(line):
    part, start = _part_and_start(line)
    return _write(start + line["point"] * part)


RULES = {
    "nl_read": {
        "result": {
            "words": "the number at the marked point: the size of one part between marks, times how many parts the "
                     "point is from 0, added to 0's number; in any form equal to it",
            "run": _at,
            "same": lambda v: str(_num(v)),
        },
        "part": {
            "words": "the size of one part between marks: the difference between two labelled numbers, over how "
                     "many parts apart their marks are",
            "run": lambda line: _write(_part_and_start(line)[0]),
            "same": lambda v: str(_num(v)),
        },
    },
}
