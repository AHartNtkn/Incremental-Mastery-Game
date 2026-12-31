"""A long striped straw."""

X, FY, TOP = -1.6, .5, 7.6


def draw(k):
    k.at(X, 0)
    k.leaning("white", .6, TOP + .55, 1.55, TOP + 2.7, FY + .15, .55, .3)
    for i in range(3):
        a = .12 + i * .31
        k.leaning("red", .6 + .95 * a, TOP + .55 + 2.15 * a, .6 + .95 * (a + .15), TOP + .55 + 2.15 * (a + .15), FY + .11, .56, .05)
