"""A wind gauge, its cups turning, over a rain jar."""


def draw(k):
    k.cyl("metal", 0, .6, 0, .7, .3)
    k.cyl("white", 0, .6, .3, .13, 3.8)
    k.rod("metal", 0, .6, 4.1, .08, 2.6)
    for x, m in ((-1.3, "orange"), (1.3, "teal")):
        k.ball(m, x, .5, 4.1, .38)
    k.ball("orange", 0, .1, 4.15, .32)
    k.box("red", .5, .56, 3, 1, .1, .5)
    k.cyl("glass", 1, .7, 0, .42, 1.3)
    k.cyl("water", 1, .7, 0, .44, .6)
