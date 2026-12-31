"""A golden rim and spout for the great jug, with a wheel of lemon sitting on it."""

X, FY, TOP, U = -1.2, .5, 7.6, 1.45


def draw(k):
    k.at(X, 0)
    k.box("lamp", 0, FY - .18, TOP - .02, 2 * U + .28, .3, .42, colour="#ffe28a")
    k.leaning("lamp", -U + .05, TOP, -U - .5, TOP + .4, FY - .16, .46, .4, colour="#ffe28a")
    x, y, z = -.65, FY + .3, TOP + .12
    k.cyl("cheese", x, y, z, .76, .2, colour="#ffe28a")
    k.cyl("white", x, y, z + .2, .62, .03, no_shadow=True)
    k.cyl("cheese", x, y, z + .23, .5, .03, no_shadow=True, colour="#ffeea2")
    for a in (0, 1.05, 2.09):
        k.turned("white", x, y, z + .26, 1.0, .14, .03, a, no_shadow=True)
