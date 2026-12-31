"""Long division: a packing house with a tall thin stock rack. Its lift brings down the next lot, which is shared equally into
three tubs, two balls each, and the one that will not go round waits on its own saucer."""


def crate(k, x, y, z, w=1.4, h=1.2, d=1.1):
    k.box("card", x, y, z, w, d, h)
    k.box("cream", x, y - .04, z + h * .25, w * .46, .08, h * .34)
    k.box("tape", x, y - .02, z + h - .02, .26, d + .04, .06)


def cat(k, x, y, z):
    """Sitting up there, watching, its tail hung over the edge."""
    k.ball("orange", x, y + .15, z + .42, .56)
    k.ball("cream", x, y - .28, z + .38, .28)
    k.ball("orange", x, y - .2, z + 1.12, .48)
    for side in (-1, 1):
        k.cone("orange", x + side * .32, y - .1, z + 1.4, .25, 0, .7)
        k.box("black", x + side * .22, y - .74, z + 1.14, .12, .1, .16)
        k.ball("cream", x + side * .24, y - .52, z + .1, .17)
    k.ball("cream", x, y - .62, z + .93, .17)
    k.box("orange", x + .55, y - .55, z - 1.0, .24, .2, 1.25)
    k.ball("cream", x + .55, y - .45, z - 1.0, .17)


def tub(k, x, y):
    """One share: two balls, like the next."""
    k.cyl("cream", x, y, 0, .43, .8)
    k.cyl("purple", x, y, .22, .46, .28)
    k.cyl("white", x, y, .8, .48, .14)
    for side in (-1, 1):
        k.ball("red", x + side * .21, y - .05, 1.12, .24)


def draw(k):
    # the packing house, its flat roof waiting for things
    k.box("teal", -1.45, 0, 0, 4.1, 3.4, 3.4)
    k.box("cream", -1.45, -.06, 3.15, 4.16, .1, .25)
    k.box("lightwood", -1.45, -.15, 3.4, 4.3, 3.65, .3)
    for y in (-.15, 3.3):
        k.box("cream", -1.45, y, 3.7, 4.3, .2, .16)
    for x in (-3.5, .6):
        k.box("cream", x, -.15, 3.7, .2, 3.65, .16)
    k.door(-1.4, 0)
    k.window(-2.85, 0, 1.0, .7, 1.1)
    k.window(0.0, 0, 1.0, .7, 1.1)
    # the rack: lots still waiting their turn
    for x in (.7, 3.1):
        k.box("purple", x, .7, 0, .3, .3, 8.6)
        k.box("purple", x, 1.9, 0, .3, .3, 10.0)
    k.box("teal", 1.9, 2.05, 0, 2.3, .1, 2.6)
    for z in (4.5, 6.7):
        k.box("purple", 1.9, .65, z, 2.7, 1.1, .25)
    k.box("purple", 1.9, 1.85, 9.8, 2.7, .3, .35)
    crate(k, 1.9, .7, 4.75, 1.7)
    crate(k, 1.9, .7, 6.95, 1.7)
    cat(k, 1.75, 1.05, 8.15)
    # the lift, bringing the next lot down
    k.disc("yellow", 1.9, 1.7, 9.95, .45, .2)
    k.disc("black", 1.9, 1.65, 9.95, .14, .1)
    for x in (.98, 2.82):
        k.box("black", x, .15, 2.7, .1, .1, 1.5)
        k.leaning("black", x, 4.2, 1.9, 4.75, .15, .1, .1)
    k.box("yellow", 1.9, -.25, 2.3, 2.2, 1.1, .4)
    k.box("card", 1.9, -.1, 2.7, 1.7, .9, .75)
    k.box("cream", 1.9, -.14, 2.85, .6, .08, .35)
    k.box("darkwood", 1.9, 0, 3.45, 1.5, .7, .04)
    for dx, dy, dz in ((-.48, .45, .05), (0, .45, .05), (.48, .45, .05), (-.26, .15, 0), (.26, .15, 0)):
        k.ball("red", 1.9 + dx, dy, 3.55 + dz, .24)
    # a tub for each share
    for x in (.75, 1.93, 3.11):
        tub(k, x, -.55)
    # and the one that will not go round
    k.cyl("brass", -.3, -.75, 0, .42, .14)
    k.cyl("cream", -.3, -.75, .14, .32, .06)
    k.ball("red", -.3, -.75, .46, .3)
