"""Grade 4: repeat_nth's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A repeating pattern is given by the list of items in one repeat, its
unit; positions count from 1; an item is written as the pattern writes it. A division with remainder is
[quotient, remainder].
"""


def _position(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError(n)
    return n


def _unit(unit):
    if not isinstance(unit, list) or not unit:
        raise ValueError(unit)
    return unit


def _item(division, unit):
    q, r = division
    if not 0 <= r < len(_unit(unit)) or q < 0 or (q == 0 and r == 0):
        raise ValueError(division)
    return unit[r - 1] if r else unit[-1]


RULES = {
    "repeat_nth": {
        "result": {
            "words": "the item at that position of the pattern made by writing the unit again and again: the item "
                     "whose place in the unit is what is left when the position is divided by the unit's length (the "
                     "unit's last item where nothing is left)",
            "run": lambda unit, n: _unit(unit)[(_position(n) - 1) % len(unit)],
        },
        "length": {
            "words": "the number of items in one repeat of the unit",
            "run": lambda unit: len(_unit(unit)),
        },
        "item": {
            "words": "from the position divided by the unit's length: the item of the unit at the place the remainder "
                     "names, or the unit's last item where the remainder is 0",
            "run": _item,
        },
    },
}
