"""Grade 4: digit_for_no_remainder's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The skill's own steps: the amount, in the place's unit, that what is
left over from dividing the part of n above the place makes with each digit the place could hold; each digit whose
amount b divides with nothing left; and those digits together.
"""

_PLACES = {"ones": 1, "tens": 10, "hundreds": 100, "thousands": 1000, "ten thousands": 10000,
           "hundred thousands": 100000}


def _result(n, place, b):
    p = _PLACES[place]
    top = n // (10 * p)
    rest = n % p
    return [d for d in range(10)
            if not (d == 0 and top == 0) and (top * 10 * p + d * p + rest) % b == 0]


RULES = {
    "digit_for_no_remainder": {
        "result": {
            "words": "every digit that, put in that place of n, makes a number b divides with nothing left (a "
                     "number's first digit is never 0)",
            "run": _result,
            "same": sorted,
        },
        "with_digit": {
            "words": "for each digit 0 to 9 in order, the amount of the place's unit made by what is left over (in "
                     "the next larger unit, so ten each) together with that digit",
            "run": lambda left: [10 * left + d for d in range(10)],
        },
        "digit_divides": {
            "words": "a digit whose amount (from the list of amounts for each digit 0 to 9) b divides with nothing "
                     "left",
            "check": lambda result, amounts, b: isinstance(result, int) and 0 <= result <= 9
                                                and amounts[result] % b == 0,
        },
        "gather": {
            "words": "the digits found, together, as a list",
            "run": lambda digits: digits,
            "same": sorted,
        },
    },
}
