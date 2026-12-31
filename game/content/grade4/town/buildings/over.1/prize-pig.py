"""A pink prize pig looking out of a little window over the door."""


def draw(k):
    x, y = 5.15, .12
    k.box("cream", x, y, 2.2, 1.45, .1, 1.05)
    k.box("navy", x, y - .04, 2.28, 1.27, .1, .9)
    for s in (-1, 1):
        for i, (w, h) in enumerate(((.3, .14), (.2, .14), (.1, .1))):       # pointed ears
            k.box("pink", x + s * (.36 + .03 * i), y - .18, 2.92 + i * .12, w, .1, h)
    k.ball("pink", x, y, 2.75, .48, .95)
    k.disc("ham", x, y - .54, 2.66, .23, .1)                                 # snout
    for s in (-1, 1):
        k.box("cocoa", x + s * .1, y - .58, 2.59, .09, .04, .15)
        k.box("black", x + s * .24, y - .52, 2.9, .1, .08, .15)
        k.ball("pink", x + s * .42, y - .2, 2.3, .15, .8)                    # trotters on the sill
    k.box("cream", x, y - .24, 2.14, 1.45, .24, .12)
