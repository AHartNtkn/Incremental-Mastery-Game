"""Grade 4: whole_compare_digit_count's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Two whole numbers whose largest places differ are compared by those
places alone: the number with the larger largest place (more digits) is greater. A comparison is "<", "=" or ">",
read as a against b; a place is written as its value (1000 for thousands).
"""


def _num(n):
    if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
        raise ValueError(n)
    return n


def _top_place(n):
    """The value of the number's largest place."""
    n = _num(n)
    p = 1
    while p * 10 <= n:
        p *= 10
    return p


def _result(a, b):
    pa, pb = _top_place(a), _top_place(b)
    if pa == pb:
        raise ValueError("same largest place")
    return "<" if pa < pb else ">"


def _takes(a, b):
    try:
        return _top_place(a) != _top_place(b)
    except ValueError:
        return False


def _compare_places(a, b):
    """a and b are the two numbers' largest places, each a power of ten."""
    for p in (a, b):
        if _top_place(p) != p:
            raise ValueError(p)
    if a == b:
        raise ValueError("same largest place")
    return "<" if a < b else ">"


RULES = {
    "whole_compare_digit_count": {
        "result": {
            "words": "which is greater (a against b), when their largest places differ",
            "run": _result,
            "takes": _takes,
        },
        "top_place": {
            "words": "the number's largest place: the place of its first digit",
            "run": _top_place,
        },
        "compare": {
            "words": "which number is greater (a against b), given the two numbers' largest places: the one with the "
                     "larger largest place",
            "run": _compare_places,
        },
    },
}
