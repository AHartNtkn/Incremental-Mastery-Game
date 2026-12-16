"""Grade 4: packages_spare's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

A count is a whole number. The skill's own step works on what is left over after the whole packages are filled.
"""


def _count(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _empty(left, k):
    if not 0 <= _count(left) < _count(k):
        raise ValueError("what is left over is not less than one package")
    return k - left if left else 0


RULES = {
    "packages_spare": {
        "result": {
            "words": "how many places are left empty when n things fill as few packages of size k as hold them all: "
                     "0 if k divides n, else k less the remainder of n divided by k",
            "run": lambda k, n: _empty(_count(n) % k, k),
        },
        "empty": {
            "words": "the things left over after the whole packages are filled go in one more package: the places "
                     "left empty in it, the package size less what is left over (0 when nothing is left over)",
            "run": _empty,
        },
    },
}
