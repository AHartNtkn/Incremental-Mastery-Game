"""A little fountain."""


def draw(k):
    k.cyl("cream", 0, 2.2, 0, 2.3, .5)
    k.cyl("water", 0, 2.2, .1, 1.95, .43)
    k.cyl("cream", 0, 2.2, 0, .4, 1.6)
    k.cyl("cream", 0, 2.2, 1.5, .95, .2)
    k.ball("bluechalk", 0, 2.2, 1.85, .5)
    for side in (-1, 1):
        k.bush(side * 3, .6)
        k.bush(side * 3.2, 3.6, mat="lightleaf")
