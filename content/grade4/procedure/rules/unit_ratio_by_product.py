"""Grade 4: unit_ratio_by_product's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A unit is given by its symbol or name ("h", "min"); how many of one
unit make another is a whole number. The skill's own step sets up the product: it produces the list of the two
numbers to multiply, [how many groups, how many of the smaller unit in each group].
"""

_FAMILIES = [  # each unit's size in the smallest unit of its kind
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"mg": 1, "g": 1000, "kg": 1000000},
    {"oz": 1, "lb": 16, "ton": 32000},
    {"mL": 1, "L": 1000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    {"month": 1, "year": 12},
    {"cent": 1, "dollar": 100},
]

_NAMES = {
    "millimeter": "mm", "centimeter": "cm", "meter": "m", "kilometer": "km", "inch": "in", "inches": "in",
    "foot": "ft", "feet": "ft", "yard": "yd", "mile": "mi", "milligram": "mg", "gram": "g", "kilogram": "kg",
    "ounce": "oz", "pound": "lb", "milliliter": "mL", "liter": "L", "cup": "c", "pint": "pt", "quart": "qt",
    "gallon": "gal", "second": "s", "sec": "s", "minute": "min", "hour": "h", "hr": "h", "d": "day",
    "wk": "week", "yr": "year", "dollars": "dollar", "cents": "cent",
}


def _unit(name):
    """(kind, size in the smallest unit of its kind) of a unit's name or symbol."""
    n = " ".join(str(name).split())
    for cand in (n, n.rstrip("s") if len(n) > 2 else n, n.lower(), n.lower().rstrip("s")):
        cand = _NAMES.get(cand, cand)
        for k, fam in enumerate(_FAMILIES):
            if cand in fam:
                return k, fam[cand]
    raise ValueError(name)


def _ratio(a, b):
    """How many of the smaller of two units of one kind make one of the larger."""
    (ka, x), (kb, y) = _unit(a), _unit(b)
    if ka != kb or x == y:
        raise ValueError("not two different units of one kind")
    big, small = max(x, y), min(x, y)
    if big % small:
        raise ValueError("not a whole number of the smaller")
    return big // small

def _groups_check(result, a, b):
    return (isinstance(result, list) and len(result) == 2
            and all(isinstance(x, int) and not isinstance(x, bool) and x > 1 for x in result)
            and result[0] * result[1] == _ratio(a, b))


RULES = {
    "unit_ratio_by_product": {
        "result": {
            "words": "how many of the smaller unit make one of the larger",
            "run": _ratio,
        },
        "groups": {
            "words": "one of the larger unit seen as equal groups of the smaller unit: how many groups, and how many "
                     "of the smaller unit in each, to multiply",
            "check": _groups_check,
        },
    },
}
