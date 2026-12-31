"""A pot of basil on each side of the door."""


def draw(k):
    for x in (-1.15, 1.15):
        k.cyl("terracotta", x, -.45, 0, .32, .55)
        k.ball("leaf", x, -.45, .92, .4)
        k.ball("lightleaf", x - .08, -.6, 1.1, .24)
