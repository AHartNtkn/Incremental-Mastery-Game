"""Grade 4: decompose_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 (redo of steps first labelled counts_units_in) from the divided solutions. An amount as counts of
place-value units is {place's value: count}, the place's value written as a number ("0.01" for hundredths), and lists
every place the amount is written in, a place with none as 0 (dollars and cents list ones and hundredths only); a
unit is named in words ("hundreds").

The step renames one unit of a larger place as smaller units so that the place u has more: one is taken from the
nearest larger listed place that has any, each listed place between gets one less than the units of it that make one
of the place above, and u gets the units of it that make one of the listed place just above it. So 1 thousand with
0 hundreds and 0 tens becomes 9 hundreds, 9 tens and 10 ones; 3 dollars becomes 2 dollars and 100 cents.
"""
from fractions import Fraction as _F

_PLACES = {"millions": 1000000, "hundred thousands": 100000, "ten thousands": 10000, "thousands": 1000,
           "hundreds": 100, "tens": 10, "ones": 1, "tenths": _F(1, 10), "hundredths": _F(1, 100),
           "thousandths": _F(1, 1000)}


def _key(v):
    return str(v.numerator) if v.denominator == 1 else format(float(v), "g")


def _whole(q):
    if q.denominator != 1:
        raise ValueError("not a whole count")
    return int(q)


def _decompose(counts, u):
    unit = _F(_PLACES[u])
    places = {_F(str(p)): p for p in counts}
    for n in counts.values():
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("not a count")
    above = sorted(v for v in places if v > unit)
    have = [v for v in above if counts[places[v]] > 0]
    if not have:
        raise ValueError("no larger unit to rename")
    top = have[0]
    between = [v for v in above if v < top]
    out = dict(counts)
    out[places[top]] -= 1
    chain = [unit, *between, top]
    for lo, hi in zip(chain[1:-1], chain[2:]):
        out[places[lo]] += _whole(hi / lo) - 1
    ukey = places.get(unit, _key(unit))
    out[ukey] = out.get(ukey, 0) + _whole(chain[1] / unit)
    return out


RULES = {
    "decompose_unit": {
        "result": {
            "words": "the same amount with one unit of the nearest larger place that has any renamed down to the "
                     "smaller unit: that place has one fewer, each place between has one less than the units of it "
                     "that make one of the place above, and the smaller unit has as many more as make one of the "
                     "place just above it",
            "run": _decompose,
        },
    },
}
