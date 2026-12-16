"""Grade 4: frac_greatest's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: whole numbers
as numbers, fractions "7/12", mixed numbers "4 4/10"; a comparison is "<", "=" or ">".
"""
from fractions import Fraction as _F


def _val(v):
    """The exact value of a number written the way the givens write it: a whole number, "7/12", "4 4/10",
    "4.50", or a sum or product of those written with " + ", " − " or " × "."""
    if isinstance(v, bool):
        raise ValueError("not a number")
    if isinstance(v, int):
        return _F(v)
    if not isinstance(v, str):
        raise ValueError("not a number")
    s = v.strip()
    for op in (" + ", " − ", " × "):
        if op in s:
            left, right = s.rsplit(op, 1)
            a, b = _val(left), _val(right)
            return a + b if op == " + " else a - b if op == " − " else a * b
    parts = s.split()
    if len(parts) == 2:
        return _F(int(parts[0])) + _val(parts[1])
    if len(parts) != 1:
        raise ValueError("not a number")
    if "/" in s:
        n, d = s.split("/")
        return _F(int(n), int(d))
    return _F(s)


def _den(v):
    """The denominator a fraction or mixed number is written with (1 for a whole number)."""
    if isinstance(v, str) and "/" in v and not any(op in v for op in (" + ", " − ", " × ")):
        return int(v.split()[-1].split("/")[1])
    return 1


def _num(v):
    """The numerator a fraction is written with."""
    if not (isinstance(v, str) and "/" in v and len(v.split()) == 1):
        raise ValueError("not a fraction")
    return int(v.split("/")[0])


def _frac(q, d):
    """The number q written as a fraction with denominator d."""
    n = q * d
    if n.denominator != 1:
        raise ValueError("not a whole number of that unit")
    return f"{n.numerator}/{d}"


def _mixed(q, d):
    """The number q written with denominator d: a fraction below 1, a whole number, or a mixed number."""
    w, r = divmod(q * d, d)
    if r.denominator != 1:
        raise ValueError("not a whole number of that unit")
    if w == 0:
        return f"{r.numerator}/{d}"
    return int(w) if r == 0 else f"{int(w)} {r.numerator}/{d}"


def _plain(q):
    """An exact number as a whole number where it is one, otherwise as a fraction in lowest terms."""
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _value(v):
    """A form in which numbers equal in value are equal."""
    return str(_val(v))


def _cmp(a, b):
    """"<", "=" or ">": how a compares with b."""
    x, y = _val(a), _val(b)
    return "<" if x < y else "=" if x == y else ">"


def _greatest(result, xs):
    return result in xs and _val(result) == max(_val(x) for x in xs)


def _common(result, xs):
    return isinstance(result, int) and result > 0 and all(result % _den(x) == 0 for x in xs)


def _like(xs):
    if len({_den(x) for x in xs}) != 1:
        raise ValueError("not fractions with one denominator")
    return max(xs, key=_num)


def _as_written(x, xs):
    hits = [y for y in xs if _val(y) == _val(x)]
    if not hits:
        raise ValueError("no fraction of the list is equal to it")
    return hits[0]


def _count_of_unit(numerator, unit):
    if _num(unit) != 1:
        raise ValueError("not a unit fraction")
    return f"{numerator}/{_den(unit)}"


RULES = {
    "frac_greatest": {
        "result": {
            "words": "the fraction of the list with the greatest value, written as the list writes it",
            "check": _greatest,
        },
        "common_denominator": {
            "words": "a denominator every fraction of the list can be written with: a whole number that is a "
                     "multiple of each of their denominators",
            "check": _common,
        },
        "greatest_like": {
            "words": "of fractions that all have one denominator, the one with the greatest numerator, since it has "
                     "the most of the same unit fraction",
            "run": _like,
        },
        "as_written": {
            "words": "the fraction of the list that is equal to the given fraction, written as the list writes it",
            "run": _as_written,
        },
        "greatest_numerator": {
            "words": "the greatest numerator among the fractions of the list",
            "run": lambda xs: max(_num(x) for x in xs),
        },
        "largest_unit": {
            "words": "the largest unit fraction among the list's denominators: 1 over the least denominator, since "
                     "the fewer equal parts a whole is cut into, the larger each part",
            "run": lambda xs: f"1/{min(_den(x) for x in xs)}",
        },
        "count_of_unit": {
            "words": "the fraction that is that many of that unit fraction: the count over the unit's denominator",
            "run": _count_of_unit,
        },
    },
}
