"""A little world under a glass dome."""


def draw(k):
    k.cyl("lightwood", 0, 2, 0, 2.6, .5)
    k.cyl("grass", 0, 2, .5, 2.2, .3)
    k.cyl("glass", 0, 2, .8, 2.2, .5)
    k.ball("glass", 0, 2, 1.3, 2.2, 1.1)
    k.ball("brass", 0, 2, 3.8, .3)
    for x, y, z in ((-.9, .5, 1.4), (.7, .3, 1.6), (.1, .1, 1)):
        k.ball("leaf", x, y - .2, z, .5)
    k.bush(-3.4, 1, r=.45)
    k.tree(3.3, 3, kind="tall", size=.75)
