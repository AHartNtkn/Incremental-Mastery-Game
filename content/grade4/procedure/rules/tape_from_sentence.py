"""Grade 4: tape_from_sentence's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number sentence is written as the problems write it, "x = y1 + y2 +
...", in fractions with one denominator. A tape diagram is written the way the problems' givens write a tape:
{"whole": how many of its equal parts make 1, "groups": how many parts each addend's bracket holds, in order}; the
total's bracket covers every bracketed part. Fractions are "n/d", whole numbers numbers.
"""
import re
from fractions import Fraction as _F


def _frac(t):
    m = re.fullmatch(r"(\d+)/(\d+)", str(t).strip())
    if not m or int(m.group(2)) == 0:
        raise ValueError(t)
    return int(m.group(1)), int(m.group(2))


def _value(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    n, d = _frac(v)
    return _F(n, d)


def _sides(sentence):
    left, right = str(sentence).split("=")
    return left.strip(), [t.strip() for t in right.split("+")]


def _denominator(terms):
    ds = {_frac(t)[1] for t in terms}
    if len(ds) != 1:
        raise ValueError("the fractions don't share a denominator")
    return ds.pop()


def _draw(total, unit, addends):
    d = _frac(unit)[1]
    if _frac(unit)[0] != 1 or _denominator(addends) != d:
        raise ValueError(unit)
    if sum(_value(a) for a in addends) != _value(total):
        raise ValueError("the addends don't make the total")
    return {"whole": d, "groups": [_frac(a)[0] for a in addends]}


def _num(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _result(sentence):
    left, right = _sides(sentence)
    return _draw(left, f"1/{_denominator(right)}", right)


RULES = {
    "tape_from_sentence": {
        "result": {
            "words": "a tape cut into equal parts of the unit fraction (as many as its denominator make 1), with a "
                     "bracket for each addend over as many parts as its numerator, one after another, and the total's "
                     "bracket over them all",
            "run": _result,
        },
        "total": {
            "words": "the sentence's total, as a number (a whole number where it is one)",
            "run": lambda sentence: _num(_value(_sides(sentence)[0])),
            "same": lambda v: str(_value(v)),
        },
        "unit": {
            "words": "the unit fraction of the sentence's fractions: 1 over their shared denominator",
            "run": lambda sentence: f"1/{_denominator(_sides(sentence)[1])}",
        },
        "draw": {
            "words": "the tape: equal parts of the unit fraction, as many as its denominator making 1, a bracket for "
                     "each addend over as many parts as its numerator, and the total's bracket over all of them "
                     "(the addends adding to the total)",
            "run": _draw,
        },
    },
}
