"""Grade 4: array_part_plus_times's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions uses another skill whole, so it has
only its result.
"""

RULES = {
    "array_part_plus_times": {
        "result": {
            "words": "the two amounts together: r rows of c, and k times that, added",
            "run": lambda r, c, k: r * c + k * (r * c),
        },
    },
}
