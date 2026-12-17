"""Grade 4: frac_add_like_make_wholes's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

The method groups the fractions (splitting one into parts where no group makes a whole otherwise) into groups
that each add to one whole, and joins those wholes with what is left. Every step uses another skill whole (adding
fractions with one denominator, splitting a fraction into parts, writing a fraction as a whole number, adding whole
numbers, writing a whole number and a fraction as a mixed number), so it has no own steps: only its result. Values
are written the way the problems' givens are: fractions "7/12", mixed numbers "1 3/4", whole numbers as numbers.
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
    if not isinstance(v, str) or "/" not in v:
        raise ValueError(v)
    return int(v.strip().rsplit("/", 1)[1])


def _sum(xs):
    dens = {_den(x) for x in xs}
    if len(dens) != 1:
        raise ValueError("the denominators differ")
    d = dens.pop()
    q = sum((_value(x) for x in xs), _F(0))
    w, r = divmod(q.numerator * (d // q.denominator), d)
    return int(w) if r == 0 else (f"{w} {r}/{d}" if w else f"{r}/{d}")


def _takes(xs):
    try:
        return len(xs) >= 2 and len({_den(x) for x in xs}) == 1 and sum(_value(x) for x in xs) > 1
    except ValueError:
        return False


RULES = {
    "frac_add_like_make_wholes": {
        "result": {
            "words": "the sum of fractions that share a denominator and add to more than one whole, as a whole number "
                     "or a mixed number with that denominator: the wholes the fractions make, and what is left over; "
                     "any number equal to it counts",
            "run": _sum,
            "takes": _takes,
            "same": lambda v: str(_value(v)),
        },
    },
}
