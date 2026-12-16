"""Grade 4: frac_add_tenths_hundredths's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Every step of this method uses another skill whole (renaming tenths as hundredths, adding like fractions or their
numerators, writing a mixed number), so it has no own steps: only its result. Values are written the way the
problems' givens are: fractions "7/10", mixed numbers "1 14/100", whole numbers as numbers.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a fraction "7/10" or a mixed number "1 14/100"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    w, _, f = v.strip().rpartition(" ")
    return int(w or 0) + _F(f)


def _den(v):
    if not isinstance(v, str) or "/" not in v:
        raise ValueError(v)
    return int(v.strip().rsplit("/", 1)[1])


def _sum(xs):
    if not {_den(x) for x in xs} <= {10, 100}:
        raise ValueError("not tenths and hundredths")
    return f"{int(sum(_value(x) for x in xs) * 100)}/100"


RULES = {
    "frac_add_tenths_hundredths": {
        "result": {
            "words": "the sum of fractions in tenths and hundredths: each in tenths renamed as hundredths (numerator "
                     "times 10, over 100), then the numerators added over 100; any number equal to it counts (a "
                     "mixed number, a whole number, tenths)",
            "run": _sum,
            "same": lambda v: str(_value(v)),
        },
    },
}
