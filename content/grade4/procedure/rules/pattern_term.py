"""Grade 4: pattern_term's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Numbers are whole numbers. A pattern's rule is [the amount it grows by, what is added to that amount times the
position] (the term at position p is the first times p plus the second; the first term is position 1).
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(v)
    return v


def _rule(start, step):
    return [_whole(step), _whole(start) - step]


def _apply(rule, n):
    step, more = rule
    if _whole(n) < 1:
        raise ValueError(n)
    return _whole(step) * n + _whole(more)


RULES = {
    "pattern_term": {
        "result": {
            "words": "the term at position n of the pattern that starts at start and grows by step: start plus "
                     "step times one less than n",
            "run": lambda start, step, n: _apply(_rule(start, step), n),
        },
        "rule": {
            "words": "the pattern's rule: the term at each position is the amount it grows by times the position, "
                     "plus the first term less that amount",
            "run": _rule,
        },
        "apply": {
            "words": "the term at position n, from the pattern's rule: the amount it grows by times n, plus what "
                     "the rule adds",
            "run": _apply,
        },
    },
}
