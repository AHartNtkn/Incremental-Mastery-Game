"""Grade 4: frac_add_tenths_hundredths_as_tenths's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Every step of this method uses another skill whole (adding like fractions, renaming hundredths as tenths), so it has
no own steps: only its result. It takes only fractions in tenths and hundredths whose hundredths add to a whole number
of tenths. Values are written the way the problems' givens are: fractions "7/10", whole numbers as numbers.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a fraction "7/10" or a mixed number "1 2/10"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    w, _, f = v.strip().rpartition(" ")
    return int(w or 0) + _F(f)


def _parts(v):
    if not isinstance(v, str) or "/" not in v:
        raise ValueError(v)
    n, d = v.strip().rsplit("/", 1)
    return int(n), int(d)


def _takes(xs):
    try:
        ps = [_parts(x) for x in xs]
    except (ValueError, TypeError):
        return False
    return {d for _, d in ps} <= {10, 100} and sum(n for n, d in ps if d == 100) % 10 == 0


def _sum(xs):
    if not _takes(xs):
        raise ValueError("not tenths and hundredths whose hundredths make whole tenths")
    return f"{int(sum(_value(x) for x in xs) * 10)}/10"


RULES = {
    "frac_add_tenths_hundredths_as_tenths": {
        "result": {
            "words": "the sum of fractions in tenths and hundredths whose hundredths add to a whole number of tenths: "
                     "the hundredths (added first where there are several) renamed as tenths (numerator divided by "
                     "10, over 10), then the numerators added over 10; any number equal to it counts",
            "run": _sum,
            "takes": _takes,
            "same": lambda v: str(_value(v)),
        },
    },
}
