"""Grade 4: more_by's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number is a whole number; a count of place-value units is a record
keyed by the unit's value ({"100000": 3}), and stands for the number it makes.
"""


def _number(v):
    """A whole number, or a record of place-value counts, as the number it makes."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, dict):
        return sum(int(u) * c for u, c in v.items())
    raise ValueError(v)


def _set_place(n, counts):
    """n with the count of each named place replaced by the given count, its other places unchanged."""
    for u, c in counts.items():
        u = int(u)
        n = n - (n // u % 10) * u + c * u
    return n


def _split(result, n):
    """result is [a, b] with a + b = n, a a whole number of some place's units and b less than one of that unit."""
    if not (isinstance(result, list) and len(result) == 2 and all(type(x) is int and x >= 0 for x in result)):
        return False
    a, b = result
    if a + b != n or a == 0:
        return False
    u = 10
    while u <= a:
        if a % u == 0 and b < u:
            return True
        u *= 10
    return False


RULES = {
    "more_by": {
        "result": {
            "words": "the number that much larger than n: n and d added",
            "run": lambda n, d: n + d,
            "same": _number,
        },
        "set_place": {
            "words": "the number with one place's count replaced by the new count, every other place unchanged",
            "run": _set_place,
        },
        "split": {
            "words": "the number split in two at one of its places: the part that is a whole number of that place's "
                     "units, and the rest, less than one of those units",
            "check": _split,
        },
    },
}
