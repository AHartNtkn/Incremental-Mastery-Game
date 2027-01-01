# The town's lab, built as a giant microscope: a five-pip lens has swung down over the number on the slide.
# The shapes the upgrades repaint are kept here, so each lands exactly on them.
import math

ARM = [(2.9, 2.2), (3.15, 4.6), (3.05, 6.7), (1.5, 8.5), (-.2, 8.95)]
TUBE = [(.05, 7.75), (-.75, 10.2)]
HUB = (0, 7.6)
BARE = "card"   # unpainted, until the upgrades


def bar(k, mat, pts, y, thick, d):
    """A curved bar through the points, seen from the front."""
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        k.leaning(mat, x0, z0, x1, z1, y, thick, d)
    for x, z in pts[1:-1]:
        k.disc(mat, x, y, z, thick / 2, d)


def draw(k):
    # The foot, with its porch.
    k.box(BARE, 0, 0, 0, 6, 2.6, 2.18)
    k.box("metal", 0, 0, 2.18, 6, 2.6, .04)
    k.box("cream", 0, -.08, 0, 1.9, .12, 2.2)
    k.door(0, -.04, mat="door")
    for x in (-2.0, 2.0):
        k.window(x, 0, .55, 1.1, 1.0)

    bar(k, BARE, ARM, 1.3, 1.15, 1.0)

    # The stage, held by the arm, with the slide on it.
    k.box("black", 0, .25, 2.3, 3.6, 1.45, .35)
    k.box("black", 2.4, 1.0, 2.3, 1.3, .7, .35)
    k.box("black", 0, .7, 2.2, .5, .5, .1)
    k.sign("45", 0, .2, 2.65, 2.0, 1.45, mat="glass", ink="navy", letter=2)

    bar(k, BARE, TUBE, .75, 1.3, 1.0)
    k.leaning("black", -.75, 10.2, -.84, 10.48, .8, 1.0, .9)

    # The lens that has been picked: its face is a die showing five.
    k.box("white", 0, .2, 4.9, 1.8, .6, 1.9)
    k.box("black", 0, .3, 4.6, 1.0, .5, .3)
    for dx, dz in ((-.5, -.5), (.5, -.5), (0, 0), (-.5, .5), (.5, .5)):
        k.box("navy", dx, .12, 5.6 + dz, .4, .08, .4)
    k.disc("metal", HUB[0], .15, HUB[1], .9, .9)
    k.disc("black", HUB[0], .05, HUB[1], .28, .2)
