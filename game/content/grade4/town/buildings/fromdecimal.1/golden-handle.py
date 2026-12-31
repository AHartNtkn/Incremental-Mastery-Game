"""A great golden handle."""

X, FY, TOP, U, Z0 = -1.6, .5, 7.6, 1.6, .4


def draw(k):
    k.at(X, 0)
    for z in (Z0 + 1.25, TOP - 1.75):
        k.box("lamp", -U - .34, FY + .12, z, .68, .5, .75, colour="#ffe28a")
    k.box("lamp", -U - .5, FY + .1, Z0 + 1.25, .54, .5, TOP - Z0 - 2.25, colour="#ffe28a")
