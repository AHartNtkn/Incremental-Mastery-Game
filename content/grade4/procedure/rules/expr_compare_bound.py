"""Grade 4: expr_compare_bound's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An expression is written as the problems write it ("3/4 + 1/6"); a
comparison is "<", "=" or ">", read from the first expression to the second. The method compares one addend of a sum
of positive numbers with the other side (by the question that compares those two numbers) and, where that addend is
already at least the other side, concludes that the sum is greater without working it out. It takes only such values.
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



def _bound(left, part):
    """A sum of positive numbers, and how one of its addends compares with the other side: the sum compared with it."""
    t = _tokens(left)
    if "+" not in t or "−" in t or "÷" in t or "×" in t or any(isinstance(v, _F) and v <= 0 for v in t):
        raise ValueError("not a sum of positive numbers")
    if part not in (">", "="):
        raise ValueError("an addend below the other side settles nothing")
    return ">"


def _takes(left=None, right=None, x=None, y=None):
    """A sum of positive numbers on the first side, one of whose addends alone is at least the second side."""
    left, right = (left if x is None else x), (right if y is None else y)
    t = _tokens(str(left))
    if "+" not in t or any(o in t for o in ("−", "÷", "×", "(", ")")):
        return False
    adds = [v for v in t if isinstance(v, _F)]
    return all(v > 0 for v in adds) and max(adds) >= _eval(str(right))


RULES = {
    "expr_compare_bound": {
        "result": {
            "words": "whether the two expressions have the same value, and if not which is greater: the first's value "
                     "compared with the second's",
            "run": lambda left=None, right=None, x=None, y=None: _cmp(_eval(str(left if x is None else x)),
                                                                     _eval(str(right if y is None else y))),
            "takes": _takes,
        },
        "bound": {
            "words": "a sum of positive numbers, and that one of its addends is already at least the other side: the "
                     "sum is greater, since adding more only makes it greater",
            "run": _bound,
        },
    },
}
