"""Grade 4: difference_add_up's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Each own step works on one place: the digit of b there (none where b
has no digit in that place), the 1 carried in from the place before (none at the ones) and the digit of a there. It
gives [the missing digit, the carry to the next place].
"""


def _place(target, carry=0, digit=0):
    m = (target - digit - carry) % 10
    return [m, (digit + carry + m) // 10]


RULES = {
    "difference_add_up": {
        "result": {
            "words": "a − b: the number that added to b gives a",
            "run": lambda a, b: a - b,
        },
        "place": {
            "words": "the digit that, added to b's digit at this place and the 1 carried in (if any), makes a sum "
                     "whose ones digit is a's digit at this place; and the carry to the next place: 1 if that sum "
                     "is ten or more, else 0",
            "run": _place,
        },
    },
}
