"""Grapes and a sliced orange on a plate."""


def draw(k):
    k.cyl("white", 0, 2, 0, 3.2, .2)
    k.cyl("bluechalk", 0, 2, .16, 2.5, .08)
    for x, y, z in ((-1.7, 1.4, .7), (-.9, 1.2, .7), (-2.1, 2.2, .7), (-1.2, 2.1, .7), (-.4, 2, .7), (-1.5, 1.8, 1.4), (-.8, 1.8, 1.4), (-1.1, 2, 2)):
        k.ball("purple", x, y, z, .48)
    k.cyl("leaf", -1.1, 2.1, 2.3, .1, .6)
    k.disc("orange", 1.3, 1.2, 1.2, 1, .3)
    k.disc("white", 1.3, 1.16, 1.2, .85, .1)
    k.disc("yellow", 1.3, 1.1, 1.2, .72, .1)
    k.ball("orange", 1.7, 2.9, 1, .95)
