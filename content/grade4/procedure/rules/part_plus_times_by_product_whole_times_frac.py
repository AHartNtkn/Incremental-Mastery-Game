"""Grade 4: part_plus_times_by_product_whole_times_frac's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Numbers are written the way the givens write them: whole numbers, fractions ("2/10"), mixed numbers ("35 2/10"). A
total counts in any form equal to it. A multiplication of a mixed number set up for later steps is written as what
it works on, [[k, the whole part], [k, the fraction part]], as groups_total writes it.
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


def _distribute(k, x):
    m = _re.fullmatch(r"\s*(\d+) (\d+)/(\d+)\s*", x) if isinstance(x, str) else None
    if not m or int(m[1]) == 0 or not 0 < int(m[2]) < int(m[3]):
        raise ValueError(f"{x} is not a mixed number")
    return [[_k(k), int(m[1])], [k, f"{m[2]}/{m[3]}"]]


RULES = {
    "part_plus_times_by_product_whole_times_frac": {
        "result": {
            "words": "the two amounts together, the first and k times the first: k + 1 times the first amount, in "
                     "any form equal to it",
            "run": lambda a, k: _amount_out((_k(k) + 1) * _val(a)[0], _val(a)[1]),
            "same": _same,
        },
        "count": {
            "words": "the second amount is k copies of the first, so both together are k + 1 copies of the first: "
                     "the number of copies",
            "run": lambda k: _k(k) + 1,
        },
        "distribute": {
            "words": "k times a mixed number, set up as k times its whole part plus k times its fraction part: "
                     "[[k, the whole part], [k, the fraction part]], the fraction part with the mixed number's "
                     "denominator",
            "run": _distribute,
        },
    },
}
