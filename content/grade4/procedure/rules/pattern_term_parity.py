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
    },
}
