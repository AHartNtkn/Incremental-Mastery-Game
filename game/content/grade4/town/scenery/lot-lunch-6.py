"""Jam, and toast to put it on."""


def draw(k):
    k.cyl("filling", -1.8, 1.8, 0, 1.15, 2)
    k.cyl("glass", -1.8, 1.8, 2, 1.1, .3)
    k.cyl("gingham", -1.8, 1.8, 2.2, 1.3, .4)
    k.box("cream", -1.8, .58, .6, 1.3, .1, .8)
    k.box("metal", 1.5, .6, 0, 2.8, 2.6, .25)
    for i, (x, h) in enumerate(((2.1, 2.2), (1.5, 1.9), (.9, 1.6))):    # three slices, one before another
        y = 2.5 - i * .75
        k.box("crust", x, y, .25, 1.9, .34, h)
        k.box("bread", x, y - .05, .4, 1.6, .1, h - .3)
    k.box("cheese", .9, .92, 1, .6, .1, .5)
    k.bush(3.5, .4, r=.4)
