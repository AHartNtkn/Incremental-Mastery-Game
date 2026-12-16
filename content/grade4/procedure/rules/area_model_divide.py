"""Grade 4: area_model_divide's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths and areas are whole numbers. A division found whole is written
[quotient, remainder]; as a length it is the quotient.
"""


def _part(area, side):
    if side <= 0 or area % side:
        raise ValueError("the part's area isn't a whole number of the side's rows")
    return area // side


def _result(side, areas, left=0, lengths=None):
    parts = [_part(a, side) for a in areas]
    if left >= side:
        raise ValueError("what is left over would make another part")
    whole = sum(parts)
    return parts + [[whole, left] if left else whole]


def _lengths(v):
    """The lengths found, each once, in any order (a division written [q, r] gives the length q)."""
    return sorted({x[0] if isinstance(x, list) else x for x in v})


RULES = {
    "area_model_divide": {
        "result": {
            "words": "each part's length along the other side (its area divided by the known side) and the whole "
                     "other side (those lengths added, with what is left over as the remainder where there is "
                     "some), in any order, each length once",
            "run": _result,
            "same": _lengths,
        },
        "split": {
            "words": "the division each part needs: [the part's area, the known side] for each part, in order",
            "run": lambda side, areas: [[a, side] for a in areas],
        },
        "part": {
            "words": "a part's length along the other side: its area divided by the known side",
            "run": _part,
        },
        "gather": {
            "words": "the parts' lengths, listed to be added into the whole other side",
            "run": lambda lengths: list(lengths),
        },
        "whole": {
            "words": "the whole area divided by the known side: [the whole other side's length, the area left over]",
            "run": lambda length, left: [length, left],
        },
    },
}
