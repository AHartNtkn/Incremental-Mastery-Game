"""Grade 4: missing_digit_round's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A number with an unknown digit is written as the problems' givens write
it, "_" for the digit ("13_,644"); the unit and target of rounding are whole numbers. The digits are a list.
"""


def _digits(n):
    s = n.replace(",", "")
    if s.count("_") != 1 or not all(c.isdigit() or c == "_" for c in s):
        raise ValueError(f"not a number with one unknown digit: {n!r}")
    return s


def _round(x, u):
    """x rounded to the nearest multiple of u, halfway rounding up."""
    return (x + u // 2) // u * u


def _result(n, u, t):
    s = _digits(n)
    return [d for d in range(10) if (d or not s.startswith("_")) and _round(int(s.replace("_", str(d))), u) == t]


def _bounds(n, u):
    """The multiples of u on either side of every number the digit can make, and halfway between them."""
    s = _digits(n)
    lows = {int(s.replace("_", str(d))) // u * u for d in range(10)}
    if len(lows) != 1:
        raise ValueError("the unknown digit changes which multiples of the unit the number lies between")
    low = lows.pop()
    return [low, low + u // 2, low + u]


def _which(n, bounds, t):
    """The digits that put the number on t's side of halfway."""
    s = _digits(n)
    low, half, high = bounds
    if t not in (low, high):
        raise ValueError("the target isn't one of the two multiples")
    vals = {d: int(s.replace("_", str(d))) for d in range(10) if d or not s.startswith("_")}
    return [d for d, x in vals.items() if (x < half) == (t == low)]


RULES = {
    "missing_digit_round": {
        "result": {
            "words": "every digit that, put in for the unknown digit, makes the number round to the target at the "
                     "nearest unit (halfway rounds up)",
            "run": _result,
            "same": sorted,
        },
        "bounds": {
            "words": "the number with its unknown digit below the unit's place and the unit: the multiples of the unit "
                     "just below and just above it, whatever the digit, and halfway between them, as [below, halfway, "
                     "above]",
            "run": _bounds,
        },
        "which": {
            "words": "the number, the multiples it lies between with halfway, and the target: the digits that put the "
                     "number below halfway when the target is the lower multiple, or at or above halfway when it is "
                     "the higher",
            "run": _which,
            "same": sorted,
        },
    },
}
