"""A heap of shavings, and the rake."""


def draw(k):
    k.ball("shavings", -.6, 2, 0, 2.3, .75)
    k.ball("shavings", 1.6, 1.5, 0, 1.3, .8)
    for x, y, z in ((-1.4, .4, 1.1), (.2, .3, 1), (1.4, .5, .8)):
        k.cone("orange", x, y, z, .5, .15, .3)
    k.leaning("lightwood", 2.4, 0, 3.4, 3.4, .5, .15, .15)
    k.box("metal", 3.4, .4, 3.3, 1.1, .16, .2)
    for i in range(4):
        k.box("metal", 2.95 + i * .3, .42, 3.45, .1, .1, .35)
