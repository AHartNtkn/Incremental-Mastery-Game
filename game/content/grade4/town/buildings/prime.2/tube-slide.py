"""Funnel Slide: in at the funnel on the roof, down the bumps to the yard."""

LIFE = dict(does="slide", at=(2.5, 1.4, 3.23), face="right")

BENDS = ((2.8, 3.35), (3.45, 2.0), (3.95, 1.8), (4.5, .45))


def draw(k):
    k.box("metal", 3.7, 1.9, 0, .18, .3, 1.7)
    for (x0, z0), (x1, z1) in zip(BENDS, BENDS[1:]):
        k.leaning("yellow", x0, z0, x1, z1, .6, .34, 1.5)
        for y in (.48, 2.1):
            k.leaning("red", x0, z0 + .3, x1, z1 + .3, y, .26, .14)
    k.box("yellow", 4.4, .6, .25, .56, 1.5, .25)
    k.box("metal", 4.4, 1.2, 0, .2, .3, .25)
    k.cone("yellow", 2.8, 1.8, 3.23, .16, .46, 1.25)
    k.cyl("red", 2.8, 1.8, 4.48, .5, .14)
    k.cyl("black", 2.8, 1.8, 4.62, .34, .03)
