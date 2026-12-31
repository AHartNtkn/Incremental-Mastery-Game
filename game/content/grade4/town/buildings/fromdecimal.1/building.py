"""Decimal to fraction: a juice bar. The great glass jug is filled to 7 of the ten even marks on its scale, tagged 0.7,
and the little stall beside it says the same as a fraction."""

X = -1.6                  # the jug's middle
Z0, T = .4, .72           # the first tenth's foot, and a tenth's height
TOP = Z0 + 10 * T
FY = .5                   # the jug's front
U = 1.6                   # half its width


def draw(k):
    z7 = Z0 + 7 * T
    k.at(X, 0)
    k.box("bluechalk", 0, FY - .1, 0, 2 * U + .2, .9, Z0)                        # foot
    k.box("red", 0, FY, Z0, 2 * U - .3, .3, 7 * T)                              # the juice
    for s in (-1, 1):                                                           # glass walls
        k.box("bluechalk", s * (U - .08), FY - .05, Z0, .18, .4, TOP - Z0)
    k.box("white", .95, FY - .08, Z0, .85, .08, TOP - Z0, no_shadow=True)       # the scale, ten even marks
    for i in range(1, 11):
        k.box("navy", .9, FY - .12, Z0 + i * T - .14, .75, .04, .15, no_shadow=True)
    k.box("blue", 0, FY - .1, TOP - .05, 2 * U + .2, .2, .2)                    # lip and spout
    k.box("blue", 0, FY + .55, TOP - .05, 2 * U, .12, .2)
    k.leaning("blue", U - .05, TOP - .1, U + .45, TOP + .25, FY - .08, .28, .4)
    for z in (Z0 + 1.4, TOP - 1.4):                                             # handle
        k.box("bluechalk", -U - .3, FY + .2, z, .6, .4, .45)
    k.box("bluechalk", -U - .55, FY + .2, Z0 + 1.4, .35, .4, TOP - Z0 - 2.35)
    k.sign("0.7", -.75, FY - .2, z7 - 1.73, 1.8, 1.45, mat="white", letter=2)
    k.at(0, 0)
    # the stall
    k.box("teal", 2.3, 0, 0, 3.3, 1.5, 5.0)
    k.box("cream", 2.3, -.05, 5.0, 3.36, 1.6, .2)
    k.door(1.6, 0)
    k.window(3.15, 0, .75, .9, 1.0)
    k.sign("7/10", 2.3, 0, 3.08, 3.05, 1.5, mat="white", letter=2)
