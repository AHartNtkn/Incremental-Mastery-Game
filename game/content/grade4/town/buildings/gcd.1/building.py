"""Greatest common divisor: the yard's biggest sharpener, turning two pencils at once with one crank."""


def draw(k):
    k.box("red", 0, 0, 0, 6.6, 3.8, 3.6)
    k.rod("red", 0, 1.9, 3.6, 1.9, 6.6)
    k.box("cream", 0, -.06, 3.1, 6.7, 3.92, .24)
    # two pencils go in, one long and one short
    for x, y, h, mat in ((-1.6, 1.9, 3.6, "yellow"), (1.4, 1.9, 2.4, "blue")):
        k.cyl("black", x, y, 5.2, .8, .4)
        k.cyl("metal", x, y, 5.2, .9, .3)
        k.cyl(mat, x, y, 5.5, .55, h)
        k.cyl("metal", x, y, 5.5 + h, .6, .35)
        k.cyl("pink", x, y, 5.85 + h, .52, .5)
    # the one crank
    k.rod("metal", 3.6, 1.9, 3, .22, .9)
    k.disc("metal", 4, 1.2, 3, .3, .5)
    k.box("metal", 4, 1.1, 1.6, .24, .3, 1.5)
    k.ball("black", 4, .95, 1.5, .36)
    k.door(-1.7, 0, w=1.3, h=1.8, mat="yellow")
    # the window onto the shavings
    k.box("cream", 1.3, -.08, .6, 2.9, .12, 1.8)
    k.box("shavings", 1.3, -.14, .8, 2.5, .1, .8)
    k.box("glass", 1.3, -.14, 1.6, 2.5, .1, .6)
    k.on_ground(lambda: [k.box("shavings", 1.6 + .6 * i, -.7 - .25 * (i % 2), 0, .5, .3, .08) for i in range(3)])
