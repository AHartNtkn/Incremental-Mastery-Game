"""Grade 4: less_by's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number is a whole number, written as a number; a number written in
place-value units is the list of its terms, one for each nonzero digit, the digit times its place's value, largest
place first ([20000, 5000, 100, 30]), as the expanded skill writes it.
"""
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value as the problems write it: 12, "1,000", "4.50", "3/4" or "1 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _number(v):
    """A whole number, from the number or from its place-value terms."""
    return sum(_val(t) for t in v) if isinstance(v, list) else _val(v)


def _place(t):
    """The value of a term's place: a term is a digit 1 to 9 times a power of ten."""
    t = int(t)
    p = 1
    while t % (10 * p) == 0:
        p *= 10
    if not 1 <= t // p <= 9:
        raise ValueError(f"{t} is not one digit's value")
    return p


def _take(terms, d):
    p = _place(d)
    out, done = [], False
    for t in terms:
        if _place(t) == p:
            if t < d:
                raise ValueError("the place has too few units to take from")
            t, done = t - d, True
        if t:
            out.append(t)
    if not done:
        raise ValueError("the number has no units in that place")
    return out


RULES = {
    "less_by": {
        "result": {
            "words": "the number d less than n: n minus d (written as a number or as its place-value terms)",
            "run": lambda n, d: _out(_val(n) - _val(d)),
            "same": lambda v: str(_number(v)),
        },
        "take": {
            "words": "a number written in place-value units, less an amount of one place-value unit: the same terms "
                     "with that place's term made smaller by the amount, the other places unchanged (a place left "
                     "with no units has no term)",
            "run": _take,
        },
    },
}
