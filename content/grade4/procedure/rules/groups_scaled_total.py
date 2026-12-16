"""Grade 4: groups_scaled_total's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions.
"""


def _whole(*vs):
    for v in vs:
        if isinstance(v, bool) or not isinstance(v, int) or v < 0:
            raise ValueError(v)


def _result(g, x, k_g, k_x):
    _whole(g, x, k_g, k_x)
    return (g * k_g) * (x * k_x)


def _groups(g, k_g):
    _whole(g, k_g)
    return g * k_g


RULES = {
    "groups_scaled_total": {
        "result": {
            "words": "the total of k_g times as many groups, each k_x times as large: (k_g times g) times (k_x "
                     "times x)",
            "run": _result,
        },
        "groups": {
            "words": "the new number of groups: k_g times the number of groups g",
            "run": _groups,
        },
    },
}
