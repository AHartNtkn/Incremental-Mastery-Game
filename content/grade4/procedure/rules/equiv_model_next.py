"""Grade 4: equiv_model_next's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Each model is given as the fraction it shows, "n/d" (n parts shaded
of d equal parts), in the sequence's order; a number of parts is a number.
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _next(xs, i):
    """The next term of the models' numerators (i = 0) or denominators (i = 1): the last plus the step between the
    last two."""
    fs = [_frac(x) for x in xs]
    if len(fs) < 2:
        raise ValueError("a sequence needs at least two models")
    steps = {fs[j + 1][i] - fs[j][i] for j in range(len(fs) - 1)}
    if len(steps) != 1:
        raise ValueError("the models don't change by the same step each time")
    return fs[-1][i] + steps.pop()


def _shaded(xs, parts):
    if parts != _next(xs, 1):
        raise ValueError(f"{parts} isn't the next model's number of parts")
    return f"{_next(xs, 0)}/{parts}"


RULES = {
    "equiv_model_next": {
        "result": {
            "words": "the next model's fraction: its shaded parts over its equal parts, each the last model's plus "
                     "the step by which every model's grows over the one before",
            "run": lambda xs: f"{_next(xs, 0)}/{_next(xs, 1)}",
            "same": _frac,
        },
        "parts": {
            "words": "the next model's number of equal parts: the last model's plus the step by which each model's "
                     "number of parts grows over the one before",
            "run": lambda xs: _next(xs, 1),
        },
        "shaded": {
            "words": "the next model's fraction: its number of shaded parts (the last model's plus the step by which "
                     "each model's grows over the one before) over its number of equal parts",
            "run": _shaded,
            "same": _frac,
        },
    },
}
