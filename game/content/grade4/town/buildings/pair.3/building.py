"""The rainbow house. Each band of the rainbow comes down on a pair of numbers that make 12: the first day has 3 and 4."""
import math

Z0 = 2.55           # the rainbow springs from the eaves
W = 1.1             # how thick a band is
GLOW = {"lamp": {"colour": "#ffff66"}}


def arch(k, mat, r, n=40):
    """A half ring over the middle of the house, its radius r at the middle of the band."""
    r0, r1 = r - W / 2, r + W / 2
    for i in range(n):
        a0, a1 = math.pi * i / n, math.pi * (i + 1) / n
        m, h = (a0 + a1) / 2, (a1 - a0) / 2
        c, s = math.cos(m), math.sin(m)
        k.poly(mat, [((math.sin(a0), 0, -math.cos(a0)), -math.cos(a0) * Z0), ((-math.sin(a1), 0, math.cos(a1)), math.cos(a1) * Z0),
                     ((c, 0, s), r1 * math.cos(h) + s * Z0), ((-c, 0, -s), -r0 * math.cos(h) - s * Z0),
                     ((0, -1, 0), .15), ((0, 1, 0), .3)],
               (-r1, -.15, Z0 - .02), (r1, .3, Z0 + r1), **GLOW.get(mat, {}))


def tile(k, mat, x, n):
    """The foot of a band: a white tile with n big dots, under a lintel of the band's colour."""
    k.box(mat, x, -.22, Z0 - .2, 1.6, .2, .2, **GLOW.get(mat, {}))
    k.box("white", x, -.16, 1 / 7, 1.6, .16, Z0 - .2 - 1 / 7)
    cols, rows = {1: (1, 1), 2: (2, 1), 3: (3, 1), 4: (2, 2), 6: (2, 3), 12: (3, 4)}[n]
    # dots of 4 by 3 pixels, 1 apart, set on whole pixels
    left, foot = round(x * 10) - (5 * cols - 1) // 2, 9 - (4 * rows - 1) // 2
    for i in range(cols):
        for j in range(rows):
            k.box("navy", (left + 5 * i + 2) / 10, -.19, (foot + 4 * j) / 7 + .19, .4, .02, 3 / 7, no_shadow=True)


def draw(k):
    # the house
    k.box("navy", 0, 0, 0, 5.3, 1.2, Z0 - .2)
    k.box("cream", 0, -.1, Z0 - .2, 5.3, .4, .2)
    k.box("cream", 0, .3, Z0 - .2, 5.3, .9, .2)
    # the first pair and its band
    arch(k, "teal", 1.8)
    tile(k, "teal", -1.8, 3)
    tile(k, "teal", 1.8, 4)
    # what is being split
    k.disc("white", 0, -.2, Z0 + .1, 1.25, .5)
    k.box("white", 0, -.25, 2.1, 1.7, .05, 1.6, text="12", ink="navy", letter=2)
    k.door(0, 0, 0, w=1.3, h=1.8)
