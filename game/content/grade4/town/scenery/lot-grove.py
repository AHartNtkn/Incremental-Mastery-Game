"""Four trees."""


def draw(k):
    for x, y, kind in ((-2.6, .6, "tall"), (-.8, 2.8, "round"), (1, .7, "fir"), (2.8, 2.2, "round")):
        k.tree(x, y, kind=kind, size=.95)
    k.bush(-1.2, .3, r=.45)
    k.bush(3, .4, r=.5, mat="lightleaf")
