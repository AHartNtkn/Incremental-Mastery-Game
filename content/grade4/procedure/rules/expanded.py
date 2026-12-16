"""Grade 4: expanded's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The expanded form is the list of its terms, largest place first ([20000, 7000, 80, 5]
for 20,000 + 7,000 + 80 + 5).
"""


def _expanded(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError(n)
    out, p = [], 1
    while p <= n:
        d = n // p % 10
        if d:
            out.append(d * p)
        p *= 10
    return out[::-1]


def _collect(terms):
    return sorted((t for t in terms if t), reverse=True)


RULES = {
    "expanded": {
        "result": {
            "words": "one term for each nonzero digit of the number, the digit times its place's value, largest place "
                     "first",
            "run": _expanded,
        },
        "terms": {
            "words": "the value of each of the number's digits: the nonzero ones, largest place first (a zero digit "
                     "gives no term)",
            "run": _collect,
        },
    },
}
