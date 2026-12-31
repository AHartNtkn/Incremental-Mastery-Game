"""Sunflowers looking over a fence."""


def draw(k):
    for i, (x, h) in enumerate(((-2.7, 3.2), (-1.6, 4), (-.5, 3.5), (.7, 4.3), (1.8, 3.4), (2.8, 3.9))):
        k.cyl("leaf", x, 1.6, 0, .1, h)
        k.ball("lightleaf", x + .3, 1.5, h * .45, .3, .5)
        k.disc("lamp", x, 1.3, h, .66, .16)
        k.disc("darkwood", x, 1.2, h, .26, .12)
    k.fence(-3.4, 3.4, .5, mat="white")
