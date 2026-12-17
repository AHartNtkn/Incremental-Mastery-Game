"""Grade 4: part_plus_more_double's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Numbers are written the way the givens write them: whole numbers, decimals ("140.5"), fractions and mixed numbers
("140 5/10"), with a unit after the number or "$" before it where the givens have one. A total counts in any form
equal to it. A calculation set up for a later step is written as what it works on: k times an amount plus another
is [[k, the amount], the other]; k times a mixed number set up as k times its whole part plus k times its fraction
part is [[k, the whole part], [k, the fraction part]].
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


def _dec(q, u):
    """An exact number as a decimal with as few places as it needs (none for a whole number; dollars and cents for
    money), with its unit."""
    for places in ([2] if u == "$" else range(0, 7)):
        n = q * 10 ** places
        if n.denominator == 1:
            s = str(int(n)).rjust(places + 1, "0")
            s = s[:-places] + "." + s[-places:] if places else s
            return "$" + s if u == "$" else (s + " " + u if u else s)
    raise ValueError(q)


def _total(a, d):
    (x, u), (y, w) = _val(a), _val(d)
    if u != w:
        raise ValueError("amounts in different units")
    return _dec(2 * x + y, u)


def _as_fraction(x):
    """A decimal written as a fraction or mixed number over 10, 100, ... for its places; anything else as it is."""
    if not (isinstance(x, str) and "." in x):
        return x
    den = 10 ** len(x.strip().split(".")[1])
    w, r = divmod(int(_val(x)[0] * den), den)
    return str(w) if r == 0 else f"{r}/{den}" if w == 0 else f"{w} {r}/{den}"


def _regroup(a, d):
    if _val(a)[1] != _val(d)[1]:
        raise ValueError("amounts in different units")
    return [[2, _as_fraction(a)], d]


def _regroup_same(v):
    (two, a), d = v
    return [[two, _same(a)], _same(d)]


def _distribute(k, x):
    m = _re.fullmatch(r"\s*(\d+) (\d+)/(\d+)\s*", x) if isinstance(x, str) else None
    if not m or int(m[1]) == 0 or not 0 < int(m[2]) < int(m[3]):
        raise ValueError(f"{x} is not a mixed number")
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError(k)
    return [[k, int(m[1])], [k, f"{m[2]}/{m[3]}"]]


RULES = {
    "part_plus_more_double": {
        "result": {
            "words": "the two amounts together, the first amount and the first and d more, by doubling the first "
                     "amount and adding d: twice the first amount and d, in any form equal to it",
            "run": _total,
            "same": _same,
        },
        "regroup": {
            "words": "the first amount added to the first amount and d, set up as two times the first amount, plus d: "
                     "[[2, the first amount], d], a decimal written as a fraction or mixed number over 10, 100, ... "
                     "(any equal form counts)",
            "run": _regroup,
            "same": _regroup_same,
        },
        "distribute": {
            "words": "k times a mixed number, set up as k times its whole part plus k times its fraction part: "
                     "[[k, the whole part], [k, the fraction part]], the fraction part with the mixed number's "
                     "denominator",
            "run": _distribute,
        },
    },
}
