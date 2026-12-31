"""Add with equal bottoms: a toaster house with four equal slots. A strawberry slice and a blueberry slice stand up in two of
them; the slots stay the same size however many slices there are. Its upgrades make it a little breakfast cafe."""

H, D = 3.35, 1.4                             # the toaster's top and depth
W = 3.1                                      # half the width of the first day's plain box
SLOTS = (-2.325, -.775, .775, 2.325)         # the middle of each of the four equal slots
RED, BLUE, CRUMB = "#ff7a62", "#5f9be0", "#ffeea2"


def slab(k, mat, x, y, z, stem, crown, h, r, d, **kw):
    """A slice of bread seen face on: a stem `stem` wide and h tall, and two round shoulders `crown` across."""
    k.box(mat, x, y, z, stem, d, h, **kw)
    for side in (-1, 1):
        k.disc(mat, x + side * (crown / 2 - r), y, z + h, r, d, **kw)
    k.box(mat, x, y, z + h, crown - 2 * r, d, r, **kw)


def toast(k, slot, jam):
    x, y, z = SLOTS[slot], .25, H
    slab(k, "crust", x, y, z, 1.12, 1.46, 2.5, .52, .22)
    slab(k, "cream", x, y - .08, z + .1, .86, 1.2, 2.4, .39, .1, colour=CRUMB)
    # jam spread over the top, running down in two drips
    slab(k, "red", x, y - .14, z + 1.55, .7, .94, .95, .27, .06, colour=jam)
    for dx, low in ((-.21, 1.1), (.18, 1.3)):
        k.box("red", x + dx, y - .14, z + low, .22, .06, .5, colour=jam)


def draw(k):
    for side in (-1, 1):
        k.box("black", side * 2.4, -.05, 0, .9, D, .35)
    k.box("navy", 0, .05, .1, 2 * W - .3, D - .2, .35)
    k.box("metal", 0, 0, .35, 2 * W, D, H - .35)
    k.box("white", -2.9, -.03, .8, .14, .03, 1.9)
    for x in SLOTS:
        k.box("cream", x, .08, H, 1.4, 1.14, .04)
        k.box("black", x, .26, H, 1.14, .78, .07)
    toast(k, 0, RED)
    toast(k, 2, BLUE)
    k.door(0, 0, 0, mat="door")
    for side in (-1, 1):   # two little round peepholes
        k.disc("cream", side * 1.95, -.1, 1.35, .56, .1)
        k.disc("window", side * 1.95, -.16, 1.35, .38, .08)
