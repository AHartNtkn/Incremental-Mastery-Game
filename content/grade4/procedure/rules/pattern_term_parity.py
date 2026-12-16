"""Grade 4: pattern_term_parity's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Numbers are whole numbers; whether a number is even or odd is "even" or "odd". The first terms are given as a list
(the first term is position 1). Which terms share a parity is a record {"even" or "odd", for the terms at even or at
odd positions: their parity}.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(v)
    return v


def _parity(x):
    return "odd" if _whole(x) % 2 else "even"


def _term_at(terms, position):
    ds = {_whole(b) - _whole(a) for a, b in zip(terms, terms[1:])}
    if len(ds) != 1 or _whole(position) < 1:
        raise ValueError("not a pattern that grows by one amount")
    return terms[0] + (position - 1) * ds.pop()


def _class(position):
    return "odd" if _whole(position) % 2 else "even"


def _alternate(parity, add, position):
    if parity not in ("even", "odd") or _whole(add) % 2:
        raise ValueError("what is added every two steps is odd, so those terms don't share a parity")
    return {_class(position): parity}


def _by_position(n, parities):
    return parities[_class(n)]


RULES = {
    "pattern_term_parity": {
        "result": {
            "words": "whether the term at position n of the pattern that grows by the same amount each step is even "
                     "or odd",
            "run": lambda terms, n: _parity(_term_at(terms, n)),
        },
        "parity": {
            "words": "whether a number is even or odd: even if 2 divides it (its ones digit is even), else odd",
            "run": _parity,
        },
        "advance": {
            "words": "a later term, from a term and what the steps between add: the term plus that amount",
            "run": lambda term, add: _whole(term) + _whole(add),
        },
        "term_at": {
            "words": "the term at a position, from the first terms: the first term plus the amount each step adds "
                     "times one less than the position",
            "run": _term_at,
        },
        "alternate": {
            "words": "the parity of one term and the even amount every second step adds: every term at a position "
                     "of the same kind (even or odd) as that term's has its parity, since an even number added keeps "
                     "a number's parity",
            "run": _alternate,
        },
        "by_position": {
            "words": "whether the term at position n is even or odd, from the parity shared by the terms at even or "
                     "at odd positions: the parity for n's kind of position",
            "run": _by_position,
        },
    },
}
