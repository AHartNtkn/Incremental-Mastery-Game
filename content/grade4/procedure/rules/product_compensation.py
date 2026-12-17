"""Grade 4: product_compensation's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are JSON numbers. The skill's own step sets up the
calculation the later steps do: the power of ten that the factor 9, 99 or 999 is one less than, and the other factor,
[10, 8235]; the other factor times the power of ten, less the other factor once, is the product.
"""


def _is_whole(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def _setup(a, b):
    """[power of ten, other factor], where one factor is one less than a power of ten (9, 99, 999, ...)."""
    if not (_is_whole(a) and _is_whole(b)):
        raise ValueError((a, b))
    for near, other in ((a, b), (b, a)):
        p = near + 1
        if near >= 9 and str(p).strip("0") == "1":
            return [p, other]
    raise ValueError("no factor is one less than a power of ten")


def _takes(a, b):
    """One factor is 9, 99 or 999 (one less than a power of ten)."""
    return a in (9, 99, 999) or b in (9, 99, 999)


RULES = {
    "product_compensation": {
        "result": {
            "words": "a times b",
            "run": lambda a, b: a * b,
            "takes": lambda a, b: _takes(a, b),
        },
        "setup": {
            "words": "the calculation to do: the power of ten that the factor 9, 99 or 999 is one less than, and the "
                     "other factor (the other factor times that power of ten, less the other factor once, is the "
                     "product)",
            "run": _setup,
            "same": sorted,
        },
    },
}
