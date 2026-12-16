"""Grade 4: groups_of_groups_total's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions uses another skill whole
(multiplying), so the skill has no own steps: only its result.
"""

RULES = {
    "groups_of_groups_total": {
        "result": {
            "words": "how much in all in a groups, each of b groups of size x: x times b, times a",
            "run": lambda a, b, x: a * b * x,
        },
    },
}
