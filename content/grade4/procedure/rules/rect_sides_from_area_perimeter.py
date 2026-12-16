"""Grade 4: rect_sides_from_area_perimeter's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths, areas and perimeters are plain numbers (the givens fix their
units); a rectangle's two sides are a list [length, width], in either order.
"""


def _sides(A, P):
    found = [[A // w, w] for w in range(1, A + 1) if A % w == 0 and w <= A // w and 2 * (w + A // w) == P]
    if len(found) != 1:
        raise ValueError("no single rectangle with whole-number sides has this area and perimeter")
    return found[0]


def _pick(pairs, perimeters, P):
    hits = [pr for pr, p in zip(pairs, perimeters) if p == P]
    if len(pairs) != len(perimeters) or len(hits) != 1:
        raise ValueError("not exactly one pair has the perimeter")
    return hits[0]


RULES = {
    "rect_sides_from_area_perimeter": {
        "result": {
            "words": "the length and width: the two whole numbers whose product is the area and whose sum is half "
                     "the perimeter (in either order)",
            "run": _sides,
            "same": sorted,
        },
        "pick": {
            "words": "the pairs of sides that make the area, each pair's perimeter, and the given perimeter: the "
                     "pair whose perimeter is the given one (its two sides in either order)",
            "run": _pick,
            "same": sorted,
        },
    },
}
