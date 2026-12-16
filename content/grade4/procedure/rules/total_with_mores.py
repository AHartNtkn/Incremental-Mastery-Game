"""Grade 4: total_with_mores's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. All values are whole numbers. Every step of the skill's solutions uses
another skill whole (adding whole numbers), so the skill has only its result.
"""


def _wholes(v):
    """The whole numbers in a number or a list of them (an empty list holds none)."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return [v]
    if isinstance(v, list):
        return [n for x in v for n in _wholes(x)]
    raise ValueError(v)


def _total(a, ds, others):
    (a,) = _wholes(a)
    return a + sum(a + d for d in _wholes(ds)) + sum(_wholes(others))


RULES = {
    "total_with_mores": {
        "result": {
            "words": "the base amount, each amount that much more than it (the base plus each difference), and the "
                     "other amounts, all added",
            "run": _total,
        },
    },
}
