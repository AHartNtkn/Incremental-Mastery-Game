"""Greatest common divisor: the yard's biggest sharpener, turning two pencils at once with one crank."""


def draw(k):
    k.box("red", 0, 0, 0, 3.6, 3.4, 4.8)
    k.rod("red", 0, 1.7, 4.8, 1.7, 3.6)
    for x in (-1.72, 1.72):
        k.rod("metal", x, 1.7, 4.8, 1.74, .16)
    # two pencils go in, one long and one short
    for x, n, mat in ((-.9, 3, "yellow"), (.9, 2, "blue")):
        k.cyl("metal", x, 1.5, 5.7, .9, .8)
        k.cyl("black", x, 1.5, 6.5, .78, .12)
        k.cyl(mat, x, 1.5, 6.6, .65, n * 1.15)
    # the one crank, on its long axle
    k.rod("black", 3.0, .5, 4.0, .14, 2.5)
    k.box("black", 4.25, .3, 2.8, .24, .24, 1.3)
    k.ball("black", 4.25, .2, 2.8, .24)
    # the spout the shavings come out of
    k.box("metal", -2.52, .4, .8, 1.46, .5, .45)
    k.door(0, 0, w=1.2, h=1.8)
    k.windows((-.75, .75), 0, 3.2, .5, .9)
    k.on_ground(lambda: [k.box("shavings", -3.5 + .5 * i, -.5 - .25 * (i % 2), 0, .42, .28, .08) for i in range(3)])
