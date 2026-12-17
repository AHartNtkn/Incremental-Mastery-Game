"""Grade 4: frac_add_like_make_one's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Adding fractions that share a denominator by making wholes: fractions (or parts split off one) that make a whole are
put together, and the wholes and what is left are counted. Every step uses another skill (splitting a fraction,
adding like fractions, a whole as a fraction, writing a mixed number) or the base, so the skill has no own steps:
only its result, the sum, written as the steps leave it (a whole number or a mixed number with that denominator).
"""
from fractions import Fraction as _F


def _value(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    w, _, f = v.strip().rpartition(" ")
    return int(w or 0) + _F(f)


def _sum(xs):
    dens = {int(x.rsplit("/", 1)[1]) for x in xs if isinstance(x, str)}
    if len(dens) != 1:
        raise ValueError("the denominators differ")
    d = dens.pop()
    q = sum(_value(x) for x in xs)
    w, r = divmod(q * d, d)
    return int(w) if r == 0 else (f"{int(w)} {int(r)}/{d}" if w else f"{int(r)}/{d}")


RULES = {
    "frac_add_like_make_one": {
        "result": {
            "words": "the sum of fractions that share a denominator, as wholes and what is left: a whole number, or a "
                     "mixed number with that denominator (a fraction with it where the sum is less than 1)",
            "run": _sum,
        },
    },
}
