"""Grade 4: repeated_sum_as_product's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A sum of equal addends is the list of its addends; a fraction is
written "n/d"; a product is written "a × b", as the problems write it.
"""
import re as _re


def _addend(x):
    s = str(x).strip()
    if not _re.fullmatch(r"\d+(/\d+)?|\d+ \d+/\d+|\d*\.\d+", s):
        raise ValueError(x)
    return s


def _product(xs):
    if not isinstance(xs, list) or len(xs) < 2 or len({_addend(x) for x in xs}) != 1:
        raise ValueError(xs)
    return f"{len(xs)} × {_addend(xs[0])}"


def _same(v):
    """A product with its two factors in either order."""
    parts = [p.strip() for p in str(v).split("×")]
    if len(parts) != 2:
        raise ValueError(v)
    return sorted(parts)


RULES = {
    "repeated_sum_as_product": {
        "result": {
            "words": "the sum written as the number of addends times the addend (or the addend times the number of "
                     "addends)",
            "run": _product,
            "same": _same,
        },
        "as_product": {
            "words": "the sum written as the number of addends times the addend (or the addend times the number of "
                     "addends)",
            "run": _product,
            "same": _same,
        },
    },
}
