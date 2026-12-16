"""Grade 4: equation_shows_times's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An equation is written as the problems write it ("30 ÷ 3 = 10",
"4 × 6 = 24"); whether it says so is true or false.
"""
import re as _re


def _relation(eq):
    """(product, [its two factors]) of a true multiplication or division equation of whole numbers."""
    s = str(eq).replace(",", "")
    m = _re.fullmatch(r"\s*(\d+)\s*([×x*÷/])\s*(\d+)\s*=\s*(\d+)\s*", s) or \
        _re.fullmatch(r"\s*(\d+)\s*=\s*(\d+)\s*([×x*÷/])\s*(\d+)\s*", s)
    if not m:
        raise ValueError(f"not a multiplication or division equation: {eq!r}")
    g = m.groups()
    if g[1] in "×x*÷/":
        a, op, b, c = int(g[0]), g[1], int(g[2]), int(g[3])
    else:
        c, a, op, b = int(g[0]), int(g[1]), g[2], int(g[3])
    if op in "×x*":
        if a * b != c:
            raise ValueError(f"{eq} doesn't hold")
        return c, [a, b]
    if b == 0 or b * c != a:
        raise ValueError(f"{eq} doesn't hold")
    return a, [b, c]


def _says(eq, k):
    product, factors = _relation(eq)
    return k in factors


RULES = {
    "equation_shows_times": {
        "result": {
            "words": "true if the number is one of the two factors the equation multiplies, or the divisor or the "
                     "quotient of the division it writes, so that it says the product (or the dividend) is that many "
                     "times the other; false if not",
            "run": _says,
        },
        "read_as_times": {
            "words": "the equation read as a product equal to one factor times the other (a division as the dividend "
                     "equal to the quotient times the divisor): true if the number is one of those factors, false if "
                     "not",
            "run": _says,
        },
    },
}
