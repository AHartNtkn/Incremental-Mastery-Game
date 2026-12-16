"""Grade 4: rect_scaled_sides's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Lengths are plain numbers (the givens fix their unit); a rectangle's
two sides are a list, in either order. Every step of the skill's solutions is in the base, so it has only "result".
"""

RULES = {
    "rect_scaled_sides": {
        "result": {
            "words": "the new rectangle's two sides: k_l times the length and k_w times the width (in either order)",
            "run": lambda l, w, k_l, k_w: [k_l * l, k_w * w],
            "same": sorted,
        },
    },
}
