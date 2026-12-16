"""Grade 4: angle_whole_from_parts' step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Every step of its solutions is a step of another skill, so it has only
its result. Measures are whole numbers of degrees.
"""

RULES = {
    "angle_whole_from_parts": {
        "result": {
            "words": "the measure of the angle the adjacent parts make together: the sum of their measures",
            "run": lambda parts: sum(parts),
        },
    },
}
