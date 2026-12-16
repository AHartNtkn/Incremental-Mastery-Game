"""Grade 4: part_plus_times_overlap's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Numbers are written the way the givens write them: whole numbers, fractions ("1/3"), mixed numbers ("5 2/3"). A
length counts in any form equal to it.
"""
import re as _re
from fractions import Fraction as _F


def _val(v):
    """(exact number, unit) of a value written the way the givens write it: a whole number, "1,050", "3/4",
    "1 5/8", "140.5", "$2.29" (unit "$"), or any of these followed by a unit ("1,050 g"); unit "" where none."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v), ""
    if not isinstance(v, str):
        raise ValueError(v)
    s = v.strip()
    unit = ""
    if s.startswith("$"):
        s, unit = s[1:].strip(), "$"
    m = _re.fullmatch(r"([\d,]+(?:\.\d+)?|\d+/\d+|[\d,]+ \d+/\d+)(?:\s+([^\d\s].*))?", s)
    if not m or (unit and m[2]):
        raise ValueError(v)
    n = m[1].replace(",", "")
    q = int(n.split()[0]) + _F(n.split()[1]) if " " in n else _F(n)
    return q, unit or (m[2] or "").strip()


def _mixed(q):
    """An exact number as a whole number where it is one, else "n/d" below 1 or "w n/d" above."""
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _same(v):
    """A number by its value and unit; anything else as it is."""
    try:
        q, u = _val(v)
        return [str(q), u]
    except ValueError:
        return v


def _k(k):
    if isinstance(k, bool) or not isinstance(k, int) or k < 0:
        raise ValueError(k)
    return k


def _amount_out(q, u):
    if u == "$":
        if (q * 100).denominator != 1:
            raise ValueError(q)
        return f"${q.numerator / q.denominator:,.2f}"
    out = _mixed(q)
    return f"{out} {u}" if u else out


def _joined(a, k, d):
    (x, u), (y, w) = _val(a), _val(d)
    if u != w or 2 * y > x:
        raise ValueError((a, d))
    return _amount_out((_k(k) + 1) * x - 2 * y, u)


RULES = {
    "part_plus_times_overlap": {
        "result": {
            "words": "the length of the first amount and k times the first joined, d taken from each where they "
                     "join: k + 1 times the first amount, less d twice",
            "run": _joined,
            "same": _same,
        },
        "count": {
            "words": "the second amount is k copies of the first, so both together are k + 1 copies of the first: "
                     "the number of copies",
            "run": lambda k: _k(k) + 1,
        },
        "overlap": {
            "words": "d taken from each of the two amounts where they join: the amount taken in all, d twice",
            "run": lambda d: _amount_out(2 * _val(d)[0], _val(d)[1]),
            "same": _same,
        },
    },
}
