"""Grade 4: rounded_difference_largest's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers. Every step is a step of another skill, so the
skill has only its result.
"""


def _largest_place(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError(n)
    return 10 ** (len(str(n)) - 1)


def _round(n, u):
    return (2 * n + u) // (2 * u) * u


def _result(a, b):
    if a < b:
        raise ValueError((a, b))
    return _round(a, _largest_place(a)) - _round(b, _largest_place(b))


RULES = {
    "rounded_difference_largest": {
        "result": {
            "words": "a minus b, each first rounded to the nearest multiple of the value of its own largest place "
                     "(half-way rounds up)",
            "run": _result,
        },
    },
}
