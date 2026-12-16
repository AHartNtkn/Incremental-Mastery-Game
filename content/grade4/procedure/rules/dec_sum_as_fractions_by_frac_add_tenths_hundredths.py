"""Grade 4: dec_sum_as_fractions_by_frac_add_tenths_hundredths's step rules (P step 3, "Each step's rule"; format
and checker in procedure/rules.py).

Every step of this method uses another skill whole (a decimal written as a fraction, fractions in tenths and
hundredths added, a fraction written as a decimal), so it has no own steps: only its result. Numbers are written
the way the problems' givens are: decimals "0.64", fractions "7/12", mixed numbers "1 14/100", whole numbers as
numbers.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a decimal "4.50", a fraction "7/12" or a mixed number "4 4/10"."""
    if isinstance(v, int):
        return _F(v)
    s = v.strip()
    if " " in s:
        w, f = s.split()
        return _F(int(w)) + _F(f)
    return _F(s)


def _decimal(q):
    """q written as a decimal: no point for a whole number, one place for tenths, two for hundredths."""
    for places in (0, 1, 2):
        n = q * 10 ** places
        if n.denominator == 1:
            n = int(n)
            if places == 0:
                return n
            return f"{n // 10 ** places}.{n % 10 ** places:0{places}d}"
    raise ValueError("not in hundredths")


RULES = {
    "dec_sum_as_fractions_by_frac_add_tenths_hundredths": {
        "result": {
            "words": "the total of the numbers, written as a decimal; any number equal to it counts",
            "run": lambda xs: _decimal(sum((_value(x) for x in xs), _F(0))),
            "same": lambda v: str(_value(v)),
        },
    },
}
