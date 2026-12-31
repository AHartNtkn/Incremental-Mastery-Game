"""Decimal to fraction: a juice bar. The great glass jug is filled to 7 of the ten even marks on its scale, tagged 0.7,
and the little stall beside it says the same as a fraction."""

X = -1.3                  # the jug's middle
Z0, T = .4, .72           # the first tenth's foot, and a tenth's height
TOP = Z0 + 10 * T
FY = .5                   # the jug's front
B, U = 1.2, 1.45          # half its width at the foot and at the brim


def wide(z):
    return B + (U - B) * (z - Z0) / (TOP - Z0)


def slab(k, mat, z0, z1, y, d, grow=0, **kw):
    """A slice of the jug, its sides leaning out with it."""
    a, b = wide(z0) + grow, wide(z1) + grow
    s = (b - a) / (z1 - z0)
    n = (1 + s * s) ** .5
    k.poly(mat, [((1 / n, 0, -s / n), (a - s * z0) / n), ((-1 / n, 0, -s / n), (a - s * z0) / n),
                 ((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), -z0), ((0, 0, 1), z1)],
           (-max(a, b), y, z0), (max(a, b), y + d, z1), **kw)


def draw(k):
    z7 = Z0 + 7 * T
    k.at(X, 0)
    slab(k, "bluechalk", 0, Z0, FY - .12, .8, .14)                                # foot
    slab(k, "red", Z0, z7, FY, .25, colour="#ff7866", no_shadow=True)             # the juice, wall to wall
    slab(k, "pink", z7 - .22, z7, FY - .03, .05, colour="#ffc4b8", no_shadow=True)  # its surface
    slab(k, "bluechalk", z7, TOP, FY + .05, .1, colour="#c4ecf4", no_shadow=True)  # empty glass
    k.box("white", -.82, FY - .02, z7 + .18, .24, .04, TOP - z7 - .4, colour="#ffffff", no_shadow=True)
    for s in (-1, 1):                                                              # the glass walls
        k.leaning("blue", s * (B + .02), Z0, s * (U + .02), TOP, FY - .1, .16, .06, colour="#5b86c2", no_shadow=True)
    for i in range(1, 11):                                                         # ten even marks
        z = Z0 + i * T
        k.box("white", wide(z) - .58, FY - .14, z - .18, .8, .04, .15, colour="#ffffff", no_shadow=True)
    k.box("blue", 0, FY - .14, TOP, 2 * U + .24, .2, .2)                          # lip
    k.box("blue", 0, FY + .5, TOP, 2 * U, .1, .18)
    k.leaning("blue", -U + .05, TOP, -U - .42, TOP + .34, FY - .12, .28, .3)       # spout
    for z in (Z0 + 1.4, TOP - 1.7):                                               # handle
        k.box("bluechalk", U + .08, FY + .2, z, .36, .4, .45)
    k.box("bluechalk", U + .25, FY + .2, Z0 + 1.4, .22, .4, TOP - Z0 - 2.65)
    k.at(0, 0)
    k.box("white", -2.99, FY - .3, z7 - .85, 2.0, .1, 1.45, text="0.7", ink="black", letter=2)   # what the jug reads
    # the stall
    k.box("teal", 2.3, 0, 0, 3.3, 1.5, 5.0)
    k.box("cream", 2.3, -.05, 5.0, 3.36, 1.6, .2)
    k.door(1.6, 0)
    k.window(3.15, 0, .75, .9, 1.0)
    k.sign("7/10", 2.3, 0, 3.08, 3.05, 1.5, mat="white", letter=2)
