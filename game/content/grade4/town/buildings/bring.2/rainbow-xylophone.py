"""Rainbow Xylophone: four bars, each shorter than the last, to drum out a tune for dancing on the roof."""

LIFE = dict(does="dance", at=(-.55, 1.45, 3.7), face="front")


def draw(k):
    k.box("navy", -.15, 2.1, 3.7, 1.4, 1.3, .3)
    for i, mat in enumerate(("red", "yellow", "green", "blue")):
        d = 1.2 - .14 * i
        x = -.66 + .34 * i
        k.box(mat, x, 2.75 - d / 2, 4.0, .22, d, .22)
        k.box("white", x, 2.75 - d / 2 + .1, 4.22, .1, .12, .03)
    for x, z in ((-.68, 5.4), (.22, 5.6)):
        k.ball("navy", x, 2.85, z, .18, no_shadow=True)
        k.box("navy", x + .13, 2.85, z, .1, .1, .6, no_shadow=True)
        k.box("navy", x + .27, 2.85, z + .45, .22, .1, .15, no_shadow=True)
