"""Grade 4: unfolded_perimeter's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A triangle's sides are a list of whole-number lengths; the fold is the
length of the side it is folded along. A shape's sides are a list of lengths, in any order. A step that only sets up
the perimeter's products produces the list of them, each as [how many sides, length], in any order.
"""
from collections import Counter as _Counter


def _unfold(sides, fold):
    rest = list(sides)
    rest.remove(fold)
    return rest + rest


def _pairs(shape):
    return sorted([n, s] for s, n in _Counter(shape).items())


RULES = {
    "unfolded_perimeter": {
        "result": {
            "words": "the perimeter of the whole shape: each side of the triangle other than the fold, twice, added",
            "run": lambda sides, fold: sum(_unfold(sides, fold)),
        },
        "unfold": {
            "words": "the whole shape's sides: the triangle's sides other than the one it is folded along, each "
                     "twice (once on each side of the fold)",
            "run": _unfold,
            "same": sorted,
        },
        "pair": {
            "words": "the perimeter as a sum of products: for each length among the shape's sides, how many sides "
                     "have it, times the length",
            "run": _pairs,
            "same": sorted,
        },
    },
}
