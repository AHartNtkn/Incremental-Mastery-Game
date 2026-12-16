"""Grade 4: digit_places_compare's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A digit in a place is written as an amount of that place's unit, the
way the problems' givens write counts of units: {unit's value: count}, such as {"0.1": 7} for 7 tenths. n is a
decimal written as a string, as the problems give it.
"""
from decimal import Decimal as _D

_PLACES = {"hundred thousands": _D(100000), "ten thousands": _D(10000), "thousands": _D(1000),
           "hundreds": _D(100), "tens": _D(10), "ones": _D(1), "tenths": _D("0.1"), "hundredths": _D("0.01"),
           "thousandths": _D("0.001")}
_NAMES = {v: k for k, v in _PLACES.items()}


def _key(u):
    return format(u.normalize(), "f")


def _digit(n, place):
    u = _PLACES[place]
    return int((_D(str(n)) / u) % 10)


def _unit(amount):
    (u, c), = amount.items()
    return _D(u), c


def _greater_place(a, b, ratio=None):
    (ua, ca), (ub, cb) = _unit(a), _unit(b)
    return _NAMES[ua] if ua * ca > ub * cb else _NAMES[ub]


def _result(n, places):
    vals = [(_digit(n, p) * _PLACES[p], p) for p in places]
    return max(vals)[1]


RULES = {
    "digit_places_compare": {
        "result": {
            "words": "the one of the two places where the digit is worth more: the place with the larger unit",
            "run": _result,
        },
        "digit_in_place": {
            "words": "the digit of n in that place, as that many of the place's unit",
            "run": lambda n, place: {_key(_PLACES[place]): _digit(n, place)},
        },
        "units_ratio": {
            "words": "how many of the smaller place's unit make one of the larger place's unit",
            "run": lambda places: int(max(_PLACES[p] for p in places) / min(_PLACES[p] for p in places)),
        },
        "greater_place": {
            "words": "the place of whichever of the two amounts is worth more (where the units' ratio is known, by "
                     "how many of the smaller unit make the larger)",
            "run": _greater_place,
        },
    },
}
