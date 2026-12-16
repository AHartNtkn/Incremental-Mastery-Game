"""Grade 4: times_as_many_chain_total's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers. Every step of the skill's solutions is a
step of product or sum, so the skill has only its result.
"""

RULES = {
    "times_as_many_chain_total": {
        "result": {
            "words": "a, b and c together, where b is k1 times a and c is k2 times b: a + k1 × a + k2 × (k1 × a)",
            "run": lambda a, k1, k2: a + k1 * a + k2 * k1 * a,
        },
    },
}
