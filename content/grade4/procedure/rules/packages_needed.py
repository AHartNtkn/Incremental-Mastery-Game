"""Grade 4: packages_needed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Every step of packages_needed's solutions is in the base or uses another skill whole (the quotient and remainder of
a division), so the skill has no own steps: only its result, a number of packages.
"""


def _count(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _needed(k, n):
    if _count(k) == 0:
        raise ValueError(k)
    return -(-_count(n) // k)


RULES = {
    "packages_needed": {
        "result": {
            "words": "the least number of packages of size k that hold at least n: n divided by k, and one more "
                     "package if anything is left over",
            "run": _needed,
        },
    },
}
