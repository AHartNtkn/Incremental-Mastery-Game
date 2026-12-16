"""Grade 4: missing_digit_compare's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A number with an unknown digit is written as the problems' givens write
it, "_" for the digit ("4_,700"); both numbers share the one digit. A comparison is "<", "=" or ">", read as the first
number against the second; for each digit 0 to 9 it is the list of ten comparisons, and where all ten are the same it
is that one comparison.
"""


def _digits(n):
    s = n.replace(",", "")
    if s.count("_") != 1 or not all(c.isdigit() or c == "_" for c in s):
        raise ValueError(f"not a number with one unknown digit: {n!r}")
    return s


def _sign(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _each_digit(a, b):
    a, b = _digits(a), _digits(b)
    return [_sign(int(a.replace("_", str(d))), int(b.replace("_", str(d)))) for d in range(10)]


def _same(v):
    return v[0] if isinstance(v, list) and len(set(v)) == 1 else v


def _by_places(a, b):
    """Numbers with their unknown digit in the same place: the first place from the left where the known digits
    differ decides, whatever the unknown digit."""
    a, b = _digits(a), _digits(b)
    if len(a) != len(b) or a.index("_") != b.index("_"):
        raise ValueError("the unknown digit isn't in the same place in both")
    for x, y in zip(a, b):
        if x != y:
            return _sign(x, y)
    return "="


RULES = {
    "missing_digit_compare": {
        "result": {
            "words": "for each digit 0 to 9 put in for the unknown digit, how the first number compares with the "
                     "second; one comparison where it is the same for every digit",
            "run": _each_digit,
            "same": _same,
        },
        "compare": {
            "words": "two numbers with the unknown digit in the same place: the comparison of the first with the "
                     "second at the first place from the left where their known digits differ (the place of the "
                     "unknown digit is the same in both, so it is skipped), the same for every digit",
            "run": _by_places,
            "same": _same,
        },
    },
}
