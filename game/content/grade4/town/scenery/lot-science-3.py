"""A telescope on its stand."""


def draw(k):
    k.cyl("lightwood", 0, 2, 0, 1.7, .4)
    for dx in (-.9, .9):
        k.leaning("darkwood", dx, .4, 0, 2.6, 1.9, .2, .2)
    k.cyl("brass", 0, 2, .4, .16, 2.2)
    k.leaning("white", -1.6, 1.8, 1.4, 4.1, 1.4, 1, 1)
    k.leaning("teal", 1.1, 3.87, 2, 4.56, 1.3, 1.24, 1.2)
    k.leaning("orange", -2.1, 1.42, -1.6, 1.8, 1.6, .6, .6)
    k.bush(-3.2, .6, r=.45)
    k.bush(3, 1, r=.5, mat="lightleaf")
