"""Grade 4: ratio_of_by_times_ten's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The method multiplies b by 10 (times_ten) and compares the product with
a, so it finds how many times b a is where that number is 10.
"""


def _ratio(a, b):
    if b <= 0 or a % b:
        raise ValueError("a is not a whole number of times b")
    return a // b


def _compare(product, a):
    if product != a:
        raise ValueError("a is not 10 times b: the method doesn't find it")
    return 10


def _takes(a, b):
    return not isinstance(a, bool) and not isinstance(b, bool) and isinstance(a, int) and isinstance(b, int) \
        and b > 0 and a == 10 * b


RULES = {
    "ratio_of_by_times_ten": {
        "result": {
            "words": "how many times b the whole number a is: the number that b is multiplied by to make a",
            "run": _ratio,
            "takes": _takes,
        },
        "compare": {
            "words": "b times 10, and a: where they are the same number, a is 10 times b, so the answer is 10",
            "run": _compare,
        },
    },
}
