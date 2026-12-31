"""A pond with reeds and a duck."""


def draw(k):
    k.on_ground(lambda: (k.cyl("sand", 0, 2, 0, 3, .08), k.cyl("water", 0, 2, 0, 2.65, .12)))
    for x, y, h in ((-2.4, 2.8, 1.5), (-2.1, 3.1, 1.9), (-1.8, 2.9, 1.3), (2.2, 3, 1.6), (2.5, 2.7, 1.2)):
        k.cyl("leaf", x, y, 0, .09, h)
        k.cyl("wood", x, y, h - .1, .15, .5)
    k.ball("white", .3, 1.6, .3, .5, .7)
    k.ball("white", .75, 1.5, .85, .27)
    k.box("orange", 1.08, 1.4, .76, .26, .2, .12)
    k.bush(-3.3, .8, r=.5)
    k.bush(3.4, 1.2, r=.45, mat="lightleaf")
