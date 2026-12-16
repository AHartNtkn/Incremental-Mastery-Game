"""Grade 4: common_factor_among's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A test is written [candidate, number, whether the candidate divides the
number with no remainder].
"""


def _passing(tests):
    by = {}
    for k, n, ok in tests:
        by.setdefault(k, []).append(ok)
    return [k for k, oks in by.items() if all(oks)]


RULES = {
    "common_factor_among": {
        "result": {
            "words": "every candidate that divides each of the numbers with no remainder, each listed once",
            "run": lambda ns, candidates: sorted({k for k in candidates if all(n % k == 0 for n in ns)}),
            "same": lambda v: sorted(set(v)),
        },
        "collect": {
            "words": "every candidate whose every test found it divides the number tested with no remainder, each "
                     "listed once (a candidate one test rules out is left out)",
            "run": lambda tests: _passing(tests),
            "same": lambda v: sorted(set(v)),
        },
    },
}
