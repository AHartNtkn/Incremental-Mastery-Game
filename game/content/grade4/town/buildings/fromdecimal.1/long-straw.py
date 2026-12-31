"""A long striped straw."""

X, FY, TOP = -1.3, .5, 7.6


def draw(k):
    k.at(X, 0)
    k.leaning("white", .4, TOP + .62, 1.35, TOP + 2.7, FY + .15, .55, .3)
    for i in range(3):
        a = .12 + i * .31
        k.leaning("red", .4 + .95 * a, TOP + .62 + 2.15 * a, .4 + .95 * (a + .15), TOP + .62 + 2.15 * (a + .15), FY + .11, .56, .05)
