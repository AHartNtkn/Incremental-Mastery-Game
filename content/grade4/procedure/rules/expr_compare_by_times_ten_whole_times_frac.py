"""Grade 4: expr_compare_by_times_ten_whole_times_frac's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An expression is written as the problems write it ("43,975 + 2,140", "5 × 2/3"); a comparison is
"<", "=" or ">", read from the first expression (left, or x) to the second (right, or y).
A count of a unit fraction is written "n × 1/d".
"""
import re
from fractions import Fraction as _F

_TOKEN = re.compile(r"\s*(?:(\d[\d,]*(?:\.\d+)?)(?:\s+(\d+)\s*/\s*(\d+)|\s*/\s*(\d+))?|([-+−×*÷()]))")


def _q(x):
    """A number as written (whole, "n/d", "w n/d", "4.50", "43,975") as an exact value."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, (int, _F)):
        return _F(x)
    v = _eval(str(x))
    return v


def _tokens(s):
    out, i, s = [], 0, s.strip()
    while i < len(s):
        m = _TOKEN.match(s, i)
        if not m or m.end() == i:
            raise ValueError(s)
        i = m.end()
        if m.group(5):
            out.append({"-": "−", "*": "×"}.get(m.group(5), m.group(5)))
        else:
            v = _F(m.group(1).replace(",", ""))
            if m.group(2):
                v += _F(int(m.group(2)), int(m.group(3)))
            elif m.group(4):
                v /= int(m.group(4))
            out.append(v)
    return out


def _eval(s):
    """The value of an expression of numbers with +, −, ×, ÷ and brackets, × and ÷ first."""
    toks, pos = _tokens(s), [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def take():
        pos[0] += 1
        return toks[pos[0] - 1]

    def atom():
        t = take()
        if t == "(":
            v = expr()
            if take() != ")":
                raise ValueError(s)
            return v
        if not isinstance(t, _F):
            raise ValueError(s)
        return t

    def term():
        v = atom()
        while peek() in ("×", "÷"):
            v = v * atom() if take() == "×" else v / atom()
        return v

    def expr():
        v = term()
        while peek() in ("+", "−"):
            v = v + term() if take() == "+" else v - term()
        return v

    v = expr()
    if pos[0] != len(toks):
        raise ValueError(s)
    return v


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="



def _as_units(n, one):
    """A count n of unit fractions, and one whole written d/d, which names the unit 1/d: "n × 1/d"."""
    q = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(one))
    if not q or q.group(1) != q.group(2):
        raise ValueError("not one whole written as a fraction")
    return f"{n} × 1/{q.group(2)}"


def _counts(e):
    t = _tokens(e)
    if len(t) != 3 or t[1] != "×" or not all(isinstance(v, _F) for v in (t[0], t[2])) or t[2].numerator != 1:
        raise ValueError(e)
    return t[0], t[2]


def _compare_counts(left, right):
    (a, u), (b, v) = _counts(left), _counts(right)
    if u != v:
        raise ValueError("different unit fractions")
    return _cmp(a, b)


RULES = {
    "expr_compare_by_times_ten_whole_times_frac": {
        "result": {
            "words": "whether the two expressions have the same value, and if not which is greater: the first's value "
                     "compared with the second's",
            "run": lambda left=None, right=None, x=None, y=None: _cmp(_eval(str(left if x is None else x)),
                                                                     _eval(str(right if y is None else y))),
        },
        "as_units": {
            "words": "a count of unit fractions, and one whole written as that unit's count over itself (d/d): the "
                     "count times the unit fraction 1/d, written n × 1/d",
            "run": _as_units,
        },
        "compare_counts": {
            "words": "two counts of the same unit fraction, each written n × 1/d: they compare as their counts",
            "run": _compare_counts,
        },
    },
}
