"""Grade 4: frac_add_like_by_whole_times_frac's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

The method's own step sees that every fraction added is the same one and sets up the product of how many there
are and that fraction; the product (whole_times_frac) and the renaming as a mixed number (to_mixed) are other
skills used whole. Values are written the way the problems' givens are: fractions "7/12", mixed numbers "1 3/4",
whole numbers as numbers; a step that sets up a calculation produces the list of values it works on.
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


def _as_times(xs):
    if len(xs) < 2 or len({x.strip() if isinstance(x, str) else x for x in xs}) != 1:
        raise ValueError("not one fraction added to itself")
    return [len(xs), xs[0]]


def _takes(xs):
    try:
        _as_times(xs)
        _den(xs[0])
        return True
    except ValueError:
        return False


def _sum(xs):
    dens = {_den(x) for x in xs}
    if len(dens) != 1:
        raise ValueError("the denominators differ")
    d = dens.pop()
    return f"{int(sum(_value(x) for x in xs) * d)}/{d}"


RULES = {
    "frac_add_like_by_whole_times_frac": {
        "result": {
            "words": "the sum of one fraction added to itself two or more times: how many times it is added times its "
                     "numerator, over its denominator; any number equal to it counts (a mixed number, a whole number)",
            "run": _sum,
            "takes": _takes,
            "same": lambda v: str(_value(v)),
        },
        "as_times": {
            "words": "a sum of one fraction added to itself, as how many times it is added and that fraction: "
                     "[how many, the fraction]",
            "run": _as_times,
            "same": lambda v: [v[0], str(_value(v[1]))],
        },
    },
}
