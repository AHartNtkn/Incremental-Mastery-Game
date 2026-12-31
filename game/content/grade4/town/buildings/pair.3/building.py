"""The rainbow house. Each band of the rainbow comes down on a pair of numbers that make 12; the first day has a plain
grey band over 3 and 4, and the other pairs wait for theirs."""
import math

Z0 = 3.15           # the rainbow springs from the eaves
W = 1.1             # how thick a band is
PAIRS = ((1.8, 3, 4, "teal"), (3.5, 2, 6, "lamp"), (5.2, 1, 12, "apple"))   # how far out, the two numbers, the colour


def arch(k, mat, r0, r1, y=-.15, d=.45, n=40, **kw):
    """A half ring over the middle of the house."""
    for i in range(n):
        a0, a1 = math.pi * i / n, math.pi * (i + 1) / n
        m, h = (a0 + a1) / 2, (a1 - a0) / 2
        c, s = math.cos(m), math.sin(m)
        k.poly(mat, [((math.sin(a0), 0, -math.cos(a0)), -math.cos(a0) * Z0), ((-math.sin(a1), 0, math.cos(a1)), math.cos(a1) * Z0),
                     ((c, 0, s), r1 * math.cos(h) + s * Z0), ((-c, 0, -s), -r0 * math.cos(h) - s * Z0),
                     ((0, -1, 0), -y), ((0, 1, 0), y + d)],
               (-r1, y, Z0 - .02), (r1, y + d, Z0 + r1), **kw)


def dots(k, mat, n, x, y, **kw):
    """n dots of 4 by 3 pixels, 1 apart, set on whole pixels on the tile whose middle is x."""
    cols, rows = {1: (1, 1), 2: (2, 1), 3: (3, 1), 4: (2, 2), 6: (2, 3), 12: (3, 4)}[n]
    left, foot = round(x * 10) - (5 * cols - 1) // 2, 11 - (4 * rows - 1) // 2
    for i in range(cols):
        for j in range(rows):
            k.box(mat, (left + 5 * i + 2) / 10, y, (foot + 4 * j) / 7 - y, .4, .02, 3 / 7, no_shadow=True, **kw)


def draw(k):
    # the plain house: a wall, an eave, a grey foot
    k.box("metal", 0, 0, 0, 12, 1.2, Z0 - .2)
    k.box("cream", 0, -.1, Z0 - .2, 12, 1.3, .2)
    for r, a, b, _ in PAIRS:
        for x, n in ((-r, a), (r, b)):
            k.box("white", x, -.16, 3 / 7, 1.6, .16, 16 / 7)
            dots(k, "navy", n, x, -.19)
    # the one band there is, still grey
    arch(k, "metal", 1.8 - W / 2, 1.8 + W / 2)
    # what is being split
    k.disc("white", 0, -.2, Z0, 1.2, .2)
    k.box("white", 0, -.25, 2.15, 1.7, .05, 1.6, text="12", ink="navy", letter=2)
    k.door(0, 0, 0, w=1.3, h=1.8)
