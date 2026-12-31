"""A great golden handle."""

X, FY, TOP, U, Z0 = -1.3, .5, 7.6, 1.45, .4


def draw(k):
    k.at(X, 0)
    for z in (Z0 + 1.3, TOP - 1.85):
        k.box("lamp", U + .13, FY + .12, z, .46, .5, .65, colour="#ffe28a")
    k.box("lamp", U + .28, FY + .1, Z0 + 1.3, .3, .5, TOP - Z0 - 2.5, colour="#ffe28a")
