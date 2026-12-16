"""Grade 4: factor_regroup's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A product is written as the list of its factors, a bracketed product
inside it as a list of its own: [2, [3, 7]] is 2 × (3 × 7), [[2, 3], 7] is (2 × 3) × 7. Factors may be written in
either order. The factors a step shows are a list of whole numbers, in any order.

The skill's problems give n = a × q (a is left out where it isn't given) and a factor d of a; its answer is n written
as c × (d × q), with c × d = a, or as d × (c × q), and the factors of n this shows: [[c, [d, q]], [c, d]].
A step elsewhere that uses the skill whole may write the regrouped product alone.
"""
import json as _json


def _is_num(x):
    return isinstance(x, int) and not isinstance(x, bool)


def _canon(p):
    """A product with its factors' order dropped, at every level."""
    if _is_num(p):
        return p
    if not isinstance(p, list) or len(p) < 2:
        raise ValueError(p)
    return sorted((_canon(x) for x in p), key=lambda x: (not _is_num(x), _json.dumps(x)))


def _value(p):
    if _is_num(p):
        return p
    v = 1
    for x in p:
        v *= _value(x)
    return v


def _is_product(v):
    return isinstance(v, list) and len(v) >= 2 and all(_is_num(x) or isinstance(x, list) for x in v) \
        and any(isinstance(x, list) for x in v) and all(_is_num(y) for x in v if isinstance(x, list) for y in x)


def _split(a, d):
    if a % d:
        raise ValueError("d is not a factor of a")
    return [a // d, d]


def _parts(n, a, q, d):
    """(c, d, q) with c × d = a and a × q = n; a is n ÷ q where it isn't given."""
    if a is None:
        if n % q:
            raise ValueError("q is not a factor of n")
        a = n // q
    elif a * q != n:
        raise ValueError("n is not a × q")
    c, d = _split(a, d)
    return c, d, q


def _result_check(result, n, a, q, d):
    """Every product in the answer is c, d and q regrouped with c or d alone outside the bracket; there is at least
    one; every factor the answer names is c or d."""
    c, d, q = _parts(n, a, q, d)
    items = [result] if _is_product(result) else result
    if not isinstance(items, list):
        return False
    products = [x for x in items if _is_product(x)]
    if not products:
        return False
    for p in products:
        try:
            x, (y, z) = _two_parts(p)
        except ValueError:
            return False
        if x not in (c, d) or sorted([x, y, z]) != sorted([c, d, q]):
            return False
    return all(isinstance(it, list) and all(_is_num(x) and x in (c, d) for x in it)
               for it in items if not _is_product(it))


def _substitute(split, q, a=None):
    """(c × d) × q: the factor a written as its split, in brackets."""
    if a is not None and _value(split) != a:
        raise ValueError("the split isn't a")
    return [list(split), q]


def _two_parts(p):
    """(the factor outside the bracket, the bracket's two factors) of x × (y × z)."""
    if len(p) != 2:
        raise ValueError(p)
    outs = [x for x in p if _is_num(x)]
    ins = [x for x in p if isinstance(x, list)]
    if len(outs) != 1 or len(ins) != 1 or len(ins[0]) != 2 or not all(_is_num(y) for y in ins[0]):
        raise ValueError(p)
    return outs[0], ins[0]


def _regroup_check(result, product):
    """x × (y × z) regrouped: one factor of the bracket comes out, the other goes in with the factor outside."""
    z, (x, y) = _two_parts(product)
    r_out, r_in = _two_parts(result)
    return any(r_out == u and sorted(r_in) == sorted([w, z]) for u, w in ((x, y), (y, x)))


def _shown_check(result, product, inner=None):
    """Factors of the number that the written product shows: each factor written in it, outside or in the bracket,
    or the value of the bracket; at least one."""
    if not isinstance(result, list) or not result:
        return False
    if not _is_product(product) and not (isinstance(product, list) and all(_is_num(x) for x in product)):
        raise ValueError(product)
    allowed = {x for x in product if _is_num(x)}
    for x in product:
        if isinstance(x, list):
            allowed |= set(x) | {_value(x)}
    if inner is not None:
        if not any(isinstance(x, list) and _value(x) == inner for x in product):
            raise ValueError("inner isn't the bracket's value")
        allowed.add(inner)
    return all(x in allowed for x in result)


RULES = {
    "factor_regroup": {
        "result": {
            "words": "n written as c × (d × q), where c × d is a = n ÷ q (or with d alone outside the bracket, "
                     "d × (c × q)), and, if named, the factors c and d of n that this shows",
            "check": _result_check,
        },
        "split": {
            "words": "a written as c × d: c is a divided by d",
            "run": _split,
            "same": sorted,
        },
        "setup": {
            "words": "the division that finds the factor a with a × q = n: n and q",
            "run": lambda n, q: [n, q],
        },
        "substitute": {
            "words": "the product with the factor a written as its split c × d, in brackets: (c × d) × q",
            "run": _substitute,
            "same": _canon,
        },
        "regroup": {
            "words": "a product x × (y × z) regrouped: one factor of the bracket taken out, the other bracketed with "
                     "the factor that was outside",
            "check": _regroup_check,
        },
        "shown": {
            "words": "factors of the number that its product shows: any of the factors written in the product, outside "
                     "the bracket or in it, or the bracket's value; at least one",
            "check": _shown_check,
        },
    },
}
