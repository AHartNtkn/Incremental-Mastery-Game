"""Grade 4: division_needs_regroup's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A count of one place-value unit is a record keyed by the unit's value
({"10": 2} is 2 tens).
"""


def _left_over(left):
    (u, c), = left.items()
    if u != "10":
        raise ValueError("not a count of tens")
    return c > 0


RULES = {
    "division_needs_regroup": {
        "result": {
            "words": "whether sharing a's tens equally among b groups leaves a ten over, which has to be changed for "
                     "ten ones",
            "run": lambda a, b: a // 10 % b != 0,
        },
        "share_tens": {
            "words": "the tens in each group when the number's tens are shared equally among the groups: the greatest "
                     "count of tens that, times the number of groups, is not more than the number's tens",
            "run": lambda a, b: {"10": a // 10 // b},
        },
        "left_over": {
            "words": "whether any tens are left after sharing: true when some are (they have to be changed for ones), "
                     "false when none are",
            "run": _left_over,
        },
    },
}
