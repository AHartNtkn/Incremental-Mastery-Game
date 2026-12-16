"""Grade 4: fact_family's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The skill's answer is four number sentences, each a string written as
the problems write expressions, with the three given numbers as given: "7/8 + 8/8 = 15/8", "15/8 − 8/8 = 7/8" (a
sentence may also be written whole-first, "4 4/5 = 4 + 4/5"). A whole number is a JSON number, a fraction "n/d", a
mixed number "w n/d".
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
    v = _F(v)
    if v.denominator == 1:
        return v.numerator
    w, r = divmod(v.numerator, v.denominator)
    return f"{w} {r}/{v.denominator}" if w else f"{r}/{v.denominator}"


def _as_given(x):
    """A given as written, a whole number as a number."""
    return int(x) if isinstance(x, str) and x.strip().isdigit() else x


def _sentence(s):
    """A sentence "a + b = c" or "c − a = b" (either side first) as (op, a, b, c) with exact values."""
    sides = str(s).split("=")
    if len(sides) != 2:
        raise ValueError(s)
    toks = [_tokens(x) for x in sides]
    if len(toks[0]) == 1:
        toks.reverse()
    (t, (c,)) = toks
    if len(t) != 3 or t[1] not in ("+", "−"):
        raise ValueError(s)
    return t[1], str(t[0]), str(t[2]), str(c)


def _family(xs):
    vals = [_q(x) for x in xs]
    if len(vals) != 3:
        raise ValueError(xs)
    i = max(range(3), key=lambda j: vals[j])
    c = xs[i]
    a, b = [xs[j] for j in range(3) if j != i]
    if _q(a) + _q(b) != _q(c):
        raise ValueError("no number is the sum of the other two")
    a, b, c = (_as_given(v) for v in (a, b, c))
    return [f"{a} + {b} = {c}", f"{b} + {a} = {c}", f"{c} − {a} = {b}", f"{c} − {b} = {a}"]


def _whole_part(x):
    """The whole number as written: a mixed number's whole, all of a whole number, none of a fraction."""
    m = re.fullmatch(r"\s*(\d+)(?:\s+\d+\s*/\s*\d+)?\s*", str(x))
    return int(m.group(1)) if m else 0


def _add(a, b, made=None, whole=None):
    """a + b: where the whole is already picked out, the sentence making that whole as written; otherwise, from the
    whole number the fraction parts make together, the sum their whole numbers and that number make."""
    if (made is None) == (whole is None):
        raise ValueError("give the whole, or the wholes the fraction parts make")
    if whole is not None:
        if _q(a) + _q(b) != _q(whole):
            raise ValueError("the parts don't make the whole")
        return f"{a} + {b} = {_as_given(whole)}"
    if (_q(a) - _whole_part(a)) + (_q(b) - _whole_part(b)) != made:
        raise ValueError("the fraction parts don't make that many wholes")
    return f"{a} + {b} = {_fmt(_whole_part(a) + _whole_part(b) + made)}"


def _rename(whole, take):
    """whole as a mixed number with just enough of its wholes renamed as take's unit to take take's fraction away."""
    w, t = _q(whole), _q(take)
    if w.denominator != 1 or t.denominator == 1:
        raise ValueError("a whole number and an amount with a fraction")
    d = int(re.search(r"/\s*(\d+)\s*$", str(take)).group(1))  # take's unit, as written
    rest = t - _whole_part(take)
    k = -(-rest.numerator // rest.denominator)
    if k > w:
        raise ValueError("not enough wholes")
    return f"{w - k} {k * d}/{d}"


def _combine(w, x):
    if _q(w).denominator != 1 or not 0 < _q(x) < 1:
        raise ValueError("not a whole number and a fraction less than 1")
    return _fmt(_q(w) + _q(x))


def _sub_sentence(whole, take, left):
    """The subtraction sentence whole − take = left, the three numbers as written, where it is true."""
    if _q(whole) - _q(take) != _q(left):
        raise ValueError("the difference isn't whole less take")
    return f"{_as_given(whole)} − {_as_given(take)} = {_as_given(left)}"


def _same_form(v):
    """A mixed number as (whole, numerator, denominator), as written."""
    m = re.fullmatch(r"\s*(\d+)\s+(\d+)\s*/\s*(\d+)\s*", str(v))
    return [int(g) for g in m.groups()] if m else v


RULES = {
    "fact_family": {
        "result": {
            "words": "of the three numbers, the greatest is the sum of the other two: the two addition sentences, the "
                     "parts in each order making the whole, and the two subtraction sentences, the whole less each "
                     "part making the other, each listed once",
            "run": _family,
            "same": lambda v: sorted(set(_sentence(s) for s in v)),
        },
        "whole": {
            "words": "the three numbers: the greatest, which is the whole the other two are parts of",
            "run": lambda xs: _fmt(max(_q(x) for x in xs)),
            "same": lambda v: str(_q(v)),
        },
        "add": {
            "words": "two parts to add, and either the whole they make (the greatest of the three numbers) or the "
                     "whole number their fraction parts make together: the addition sentence of the two parts whose "
                     "sum is that whole, or is their whole numbers and that whole number added",
            "run": _add,
            "same": _sentence,
        },
        "rename": {
            "words": "a whole number and an amount to take from it: the whole number with as few of its wholes "
                     "renamed in the amount's unit as leave enough of that unit to take the amount's fraction away",
            "run": _rename,
            "same": _same_form,
        },
        "subtract": {
            "words": "the whole, a part taken from it and the difference found: the subtraction sentence whole less "
                     "that part making the difference",
            "run": _sub_sentence,
            "same": _sentence,
        },
        "combine": {
            "words": "a whole number and a fraction less than 1: the mixed number they make",
            "run": _combine,
            "same": lambda v: str(_q(v)),
        },
    },
}
