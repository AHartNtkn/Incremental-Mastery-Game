"""Grade 4: to_mixed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d" as written (not reduced), a mixed number
"w n/d" with the fraction's own denominator; a whole number is a number (a whole number written as a string, "3",
is the same number). A sum is the list of its terms.
"""
import re


def _fraction(x):
    """(numerator, denominator) of a fraction as written."""
    m = re.fullmatch(r"(\d+)/(\d+)", str(x).strip())
    if not m or int(m[2]) == 0:
        raise ValueError(x)
    return int(m[1]), int(m[2])


def _mixed(x):
    """The fraction as a whole number and a fraction less than 1 with its denominator; a whole number where
    nothing is left over."""
    n, d = _fraction(x)
    w, r = divmod(n, d)
    if w == 0:
        raise ValueError("a fraction less than 1")
    return w if r == 0 else f"{w} {r}/{d}"


def _split(x):
    """The fraction as the sum of its most whole ones, written over its denominator, and what is left."""
    n, d = _fraction(x)
    w, r = divmod(n, d)
    if w == 0:
        raise ValueError("a fraction less than 1")
    return [f"{w * d}/{d}"] + ([f"{r}/{d}"] if r else [])


def _most_wholes(x):
    n, d = _fraction(x)
    w = n // d
    if w == 0:
        raise ValueError("a fraction less than 1")
    return f"{w * d}/{d}"


def _form(v):
    """(whole, numerator, denominator) of a whole number or mixed number as written."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return [v, 0, 1]
    m = re.fullmatch(r"(\d+)(?:\s+(\d+)/(\d+))?", str(v).strip())
    if not m:
        return ["other", v]
    return [int(m[1]), int(m[2] or 0), int(m[3] or 1)]


RULES = {
    "to_mixed": {
        "result": {
            "words": "the fraction as a mixed number: how many wholes its numerator makes (the numerator divided by "
                     "the denominator), then what is left over that same denominator; a whole number where nothing "
                     "is left over",
            "run": _mixed,
            "same": _form,
        },
        "split": {
            "words": "the fraction as a sum of two fractions with its denominator: the most whole ones it holds "
                     "(the largest multiple of the denominator not more than the numerator, over the denominator), "
                     "and what is left over",
            "run": _split,
        },
        "most_wholes": {
            "words": "the most whole ones the fraction holds, over its denominator: counting on by the denominator, "
                     "the last multiple not more than the numerator",
            "run": _most_wholes,
        },
    },
}
