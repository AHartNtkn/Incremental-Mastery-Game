"""A giant drinking bottle clipped to the side, as in a mouse's cage."""


def draw(k):
    x = 3.68
    k.cyl("glass", x, .2, 3.6, .3, 1.0)
    k.cyl("water", x, .2, 1.5, .3, 2.1)
    k.cyl("red", x, .2, 4.6, .32, .35)
    k.cyl("metal", x, .2, 1.1, .2, .4)
    k.rod("metal", x - .15, .1, 1.1, .11, .45)
    for z in (2.0, 3.9):
        k.box("metal", x - .03, -.15, z, .62, .2, .2)
