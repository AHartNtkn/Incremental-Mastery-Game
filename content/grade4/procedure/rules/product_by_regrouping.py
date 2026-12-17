"""Grade 4: product_by_regrouping's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions uses another skill (factor_regroup,
times_ten, unit_times_digit and the base), so the skill has only its result.
"""


def _is_whole(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def _product(a, b):
    if not (_is_whole(a) and _is_whole(b)):
        raise ValueError((a, b))
    return a * b


def _takes(a, b):
    """One factor is a multiple of ten."""
    return any(_is_whole(x) and x and x % 10 == 0 for x in (a, b))


RULES = {
    "product_by_regrouping": {
        "result": {
            "words": "a times b, found by writing the multiple of ten as a factor times a power of ten and regrouping "
                     "the factors",
            "run": _product,
            "takes": lambda a, b: _takes(a, b),
        },
    },
}
