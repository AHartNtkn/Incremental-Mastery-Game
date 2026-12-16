"""Grade 4: partial_products_check's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Numbers are whole numbers. A multiplication still to be done is the list of its two factors. A solution's partial
products are listed the way the givens list them: for each place of a, from the ones up, that place's value times
each place's value of b, from the ones up (places whose digit is 0 give none). One partial product checked is
[its right value, whether the solution wrote it right]; whether the whole solution is right is true or false.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _places(n):
    """A whole number's nonzero place values, from the ones up."""
    s = str(_whole(n))
    return [int(c) * 10 ** i for i, c in enumerate(reversed(s)) if c != "0"]


def _products(a, b):
    return [[x, y] for x in _places(a) for y in _places(b)]


def _partial(factors, written):
    x, y = factors
    right = _whole(x) * _whole(y)
    return [right, _whole(written) == right]


def _verdict(products, total):
    return sum(_whole(p) for p in products) == _whole(total)


def _result(a, b, parts, total):
    pp = _products(a, b)
    if len(parts) != len(pp):
        raise ValueError("the solution doesn't write one partial product for each pair of places")
    wrong = [_partial(f, w) for f, w in zip(pp, parts) if f[0] * f[1] != w]
    out = wrong + [_verdict([x * y for x, y in pp], total)]
    return out if len(out) > 1 else out[0]


RULES = {
    "partial_products_check": {
        "result": {
            "words": "each partial product the solution wrote wrong, checked ([its right value, false]), in the order "
                     "the solution lists them, and then whether the solution is right: whether its total is the sum "
                     "of the right partial products",
            "run": _result,
        },
        "products": {
            "words": "the partial products of a × b: each nonzero place value of a, from the ones up, times each "
                     "nonzero place value of b, from the ones up, each as the two factors to multiply",
            "run": _products,
            "same": lambda v: sorted(sorted(p) for p in v),
        },
        "partial": {
            "words": "one partial product checked against what the solution wrote for it: [the two factors' "
                     "product, whether the solution wrote that]",
            "run": _partial,
        },
        "verdict": {
            "words": "whether the solution is right: whether the total it wrote is the sum of the right partial "
                     "products",
            "run": _verdict,
        },
    },
}
