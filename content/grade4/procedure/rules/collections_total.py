"""Grade 4: collections_total's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. collections_total has no steps of its own: its solutions use other
skills whole.
"""

RULES = {
    "collections_total": {
        "result": {
            "words": "the total size: each count times its size, added up",
            "run": lambda pairs: sum(n * s for n, s in pairs),
        },
    },
}
