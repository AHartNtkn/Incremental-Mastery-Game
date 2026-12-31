"""An igloo of ice blocks, for either side of the house."""
import math


def igloo(k, x, S):
    y, r, mid = .1, .63, .62
    joint = "#5b86c2"
    k.box("white", x, y, 0, 2 * r, .8, mid, colour=S["SNOW"])
    k.disc("white", x, y, mid, r, .8, colour=S["SNOW"])
    for z in (.44, .84):                     # the courses of blocks
        half = r - .02 if z <= mid else math.sqrt(r * r - (z - mid) ** 2) - .02
        k.box("white", x, y - .04, z, 2 * half, .05, .13, colour=joint, no_shadow=True)
    for dx, z in ((-.3, .54), (.3, .54), (0, .94)):
        k.box("white", x + dx, y - .04, z, .1, .05, .3, colour=joint, no_shadow=True)
    k.disc("white", x, y - .35, .24, .42, .35, colour=S["PALE"])
    k.box("white", x, y - .35, 0, .84, .35, .24, colour=S["PALE"])
    k.disc("navy", x, y - .39, .22, .28, .06)
    k.box("navy", x, y - .39, 0, .56, .06, .22)
