"""A golden rim and spout for the great jug, with a wheel of lemon sitting on it."""

X, FY, TOP, U = -1.6, .5, 7.6, 1.6


def draw(k):
    k.at(X, 0)
    k.box("lamp", 0, FY - .16, TOP - .02, 2 * U + .3, .3, .42, colour="#ffe28a")
    k.leaning("lamp", U - .05, TOP - .1, U + .5, TOP + .3, FY - .14, .46, .5, colour="#ffe28a")
    x, y, z = -.6, FY + .3, TOP + .12
    k.cyl("cheese", x, y, z, .8, .2, colour="#ffe28a")
    k.cyl("white", x, y, z + .2, .64, .03, no_shadow=True)
    k.cyl("cheese", x, y, z + .23, .52, .03, no_shadow=True, colour="#ffeea2")
    for a in (0, 1.05, 2.09):
        k.turned("white", x, y, z + .26, 1.06, .14, .03, a, no_shadow=True)
