"""Grade 4: times_as_many_model's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers. A picture comparing two amounts is the list
of its two rows, each row the list of its groups' sizes.
"""


def _model(a, k):
    return [[a], [a] * k]


RULES = {
    "times_as_many_model": {
        "result": {
            "words": "a picture of one group of the amount beside k groups of it, and the amount k times as large",
            "run": lambda a, k: [_model(a, k), k * a],
        },
        "model": {
            "words": "a picture comparing the amount with k times it: a row of one group of the amount beside a row "
                     "of k groups of it",
            "run": _model,
        },
    },
}
