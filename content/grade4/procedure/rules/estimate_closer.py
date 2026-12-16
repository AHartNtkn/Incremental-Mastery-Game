"""Grade 4: estimate_closer's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An expression is written as the problems write it ("8 5/8 − 2 1/3"), with its numbers
rounded where an estimate rounds them ("9 − 2"); an estimate is written as given.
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


def _fmt(v):
    """An exact value written the way the problems write it: a whole number, "n/d" below 1, else "w n/d"."""
    v = _F(v)
    if v.denominator == 1:
        return v.numerator
    w, r = divmod(v.numerator, v.denominator)
    return f"{w} {r}/{v.denominator}" if w else f"{r}/{v.denominator}"


def _terms(e):
    t = _tokens(e)
    if len(t) != 3 or t[1] not in ("+", "−") or not all(isinstance(v, _F) for v in (t[0], t[2])):
        raise ValueError(e)
    return t


def _rounded(result, expr, estimate):
    a, op, b = _terms(expr)
    ra, rop, rb = _terms(result)
    return (rop == op and abs(ra - a) <= _F(1, 2) and abs(rb - b) <= _F(1, 2)
            and _eval(result) == _q(estimate))


def _closest(value, options):
    d = sorted((abs(_q(o) - value), i) for i, o in enumerate(options))
    if len(d) > 1 and d[0][0] == d[1][0]:
        raise ValueError("equally close")
    return options[d[0][1]]


RULES = {
    "estimate_closer": {
        "result": {
            "words": "of the estimates, the one nearest the expression's exact value",
            "run": lambda expr, estimates: _closest(_eval(expr), estimates),
            "same": lambda v: str(_q(v)),
        },
        "rounded": {
            "words": "the expression and one estimate of it: the expression with each of its numbers replaced by a "
                     "nearby round number (within a half of it) so that it works out to the estimate",
            "check": _rounded,
        },
        "closer": {
            "words": "the expression and the two estimates' rounded expressions: the estimate whose roundings changed "
                     "the exact value less (changes in the same direction partly cancel in a difference and add up "
                     "in a sum)",
            "run": lambda expr, first, second: _fmt(_eval(_closest(_eval(expr), [first, second]))),
            "same": lambda v: str(_q(v)),
        },
    },
}
