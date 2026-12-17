"""Grade 4: part_plus_times's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Numbers are written the way the givens write them: whole numbers, and money as "$2.29". A multiplication or an
addition set up for a later step is written as the two numbers it works on, in either order. Money that a step has
written in cents is a plain number of cents; written in dollars and cents it is "6 dollars 87 cents", or [dollars,
cents] where a step leaves it as those two counts.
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


def _dollars(q):
    if (q * 100).denominator != 1:
        raise ValueError(q)
    return f"${q.numerator / q.denominator:,.2f}"


def _out(q, u):
    if u == "$":
        return _dollars(q)
    out = _mixed(q)
    return f"{out} {u}" if u else out


def _cents(v):
    """How many cents an amount of money is, in any of the forms above."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, list) and len(v) == 2 and all(isinstance(c, int) and not isinstance(c, bool) for c in v):
        if not 0 <= v[1] < 100:
            raise ValueError(v)
        return 100 * v[0] + v[1]
    if isinstance(v, str):
        m = _re.fullmatch(r"\s*([\d,]+) dollars? (\d+) cents?\s*", v)
        if m:
            if int(m[2]) >= 100:
                raise ValueError(v)
            return 100 * int(m[1].replace(",", "")) + int(m[2])
        q, u = _val(v)
        if u == "$" and (q * 100).denominator == 1:
            return int(q * 100)
    raise ValueError(v)


def _form(v):
    return "cents" if isinstance(v, int) else "pair" if isinstance(v, list) else \
        "sign" if v.strip().startswith("$") else "words"


def _money(result, amount):
    return _cents(result) == _cents(amount) and _form(result) != _form(amount)


def _near_ten(amount):
    c = _cents(amount)
    up = -(-c // 10) * 10
    return [up, up - c]


def _distribute(k, x):
    m = _re.fullmatch(r"\s*(\d+) (\d+)/(\d+)\s*", x) if isinstance(x, str) else None
    if not m or int(m[1]) == 0 or not 0 < int(m[2]) < int(m[3]):
        raise ValueError(f"{x} is not a mixed number")
    return [[_k(k), int(m[1])], [k, f"{m[2]}/{m[3]}"]]


def _result(result, a, k):
    """k + 1 times the first amount, in any form equal to it; money in any of its forms (cents, dollars and cents,
    or with "$")."""
    q, u = _val(a)
    want = (_k(k) + 1) * q
    try:
        if u == "$":
            return _cents(result) == want * 100
        return _same(result) == _same(_out(want, u))
    except (ValueError, TypeError):
        return False


def _pair_same(v):
    return sorted(str(_val(x)[0]) for x in v)


RULES = {
    "part_plus_times": {
        "result": {
            "words": "the two amounts together, the first and k times the first: k + 1 times the first amount, in "
                     "any form equal to it (money in cents, in dollars and cents, or with \"$\")",
            "check": _result,
        },
        "count": {
            "words": "the second amount is k copies of the first, so both together are k + 1 copies of the first: "
                     "the number of copies",
            "run": lambda k: _k(k) + 1,
        },
        "setup": {
            "words": "both amounts together as a multiplication: the number of copies of the first amount they make "
                     "(k + 1) and the first amount, the two numbers to multiply",
            "run": lambda a, k: [_k(k) + 1, a],
            "same": _pair_same,
        },
        "total": {
            "words": "a number of copies of the first amount: that number times the first amount",
            "run": lambda copies, a: _out(_k(copies) * _val(a)[0], _val(a)[1]),
            "same": _same,
        },
        "distribute": {
            "words": "k times a mixed number, set up as k times its whole part plus k times its fraction part: "
                     "[[k, the whole part], [k, the fraction part]], the fraction part with the mixed number's "
                     "denominator",
            "run": _distribute,
        },
        "money": {
            "words": "an amount of money written another way: as dollars with \"$\", as a number of cents, or as "
                     "dollars and cents (100 cents make a dollar)",
            "check": _money,
        },
        "near_ten": {
            "words": "an amount of money in cents, written as the next multiple of ten cents at or above it and how "
                     "many cents less than that it is: [that multiple of ten, the cents it is short]",
            "run": _near_ten,
        },
        "compensate": {
            "words": "how many cents each copy was rounded up by, times the number of copies: the cents to take back "
                     "off",
            "run": lambda short, copies: _k(short) * _k(copies),
        },
    },
}
