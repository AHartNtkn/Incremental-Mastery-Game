"""Grade 4: pattern_contains's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Numbers are whole numbers. A pattern's rule is [the amount it grows by, what is added to that amount times the
position] (the term at position p is the first times p plus the second; the first term is position 1). Whether a
number is a term is its position where it is one, else false.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(v)
    return v


def _rule(start, step):
    if _whole(step) <= 0:
        raise ValueError(step)
    return [step, _whole(start) - step]


def _test(rule, v):
    step, more = rule
    p, r = divmod(_whole(v) - _whole(more), _whole(step))
    return p if r == 0 and p >= 1 else False


RULES = {
    "pattern_contains": {
        "result": {
            "words": "whether v is a term of the pattern that starts at start and grows by step: its position if it "
                     "is (v less the first term is a whole number of steps), else false",
            "run": lambda start, step, v: _test(_rule(start, step), v),
        },
        "rule": {
            "words": "the pattern's rule: the term at each position is the amount it grows by times the position, "
                     "plus the first term less that amount",
            "run": _rule,
        },
        "test": {
            "words": "whether v is a term, from the pattern's rule: its position if v less what is added is a "
                     "whole number of the amount it grows by, 1 or more of them, else false",
            "run": _test,
        },
    },
}
