"""Grade 4: frac_add_like's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Values are written the way the problems' givens are: fractions "7/12", mixed numbers "1 3/4", whole numbers as
numbers. The skill's own steps add some of the fractions (two, or a few) the same way the skill adds them all, so
the one rule "result" checks them too: a step of the skill on part of the list is the skill on that part.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a fraction "7/12" or a mixed number "1 3/4"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    w, _, f = v.strip().rpartition(" ")
    return int(w or 0) + _F(f)


def _den(v):
    """The denominator a fraction or mixed number is written with."""
    if isinstance(v, int) or "/" not in v:
        raise ValueError(v)
    return int(v.strip().rsplit("/", 1)[1])


def _add_like(xs):
    dens = {_den(x) for x in xs}
    if len(dens) != 1:
        raise ValueError("the denominators differ")
    d = dens.pop()
    n = sum(_value(x) for x in xs) * d
    return f"{int(n)}/{d}"


RULES = {
    "frac_add_like": {
        "result": {
            "words": "the sum of fractions that share a denominator: the numerators (the counts of the unit fraction) "
                     "added, over that same denominator; any number equal to it counts (a whole number, a mixed "
                     "number, or a fraction with another denominator)",
            "run": _add_like,
            "same": lambda v: str(_value(v)),
        },
    },
}
