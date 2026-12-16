"""Grade 4: groups_of_size_used's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The result is written [how much the full groups use, how much is left].
"""


def _whole(*vs):
    for v in vs:
        if isinstance(v, bool) or not isinstance(v, int) or v < 0:
            raise ValueError(v)


def _result(t, x):
    _whole(t, x)
    if x < 1:
        raise ValueError(x)
    return [t - t % x, t % x]


def _used(q, r, x):
    _whole(q, r, x)
    if not r < x:
        raise ValueError("what is left is a full group")
    return [q * x, r]


RULES = {
    "groups_of_size_used": {
        "result": {
            "words": "[how much of t the full groups of x use, how much is left]: the greatest multiple of x that "
                     "is at most t, and t less it",
            "run": _result,
        },
        "used": {
            "words": "from the number of full groups and what is left: [the number of groups times the group size, "
                     "what is left]",
            "run": _used,
        },
    },
}
