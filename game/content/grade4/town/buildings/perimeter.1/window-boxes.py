"""A box of pink flowers under each window."""


def draw(k):
    for x in (-3.65, -2.1, 2.1, 3.65):
        k.box("terracotta", x, -.42, .34, 1.15, .3, .3)
        for dx in (-.36, 0, .36):
            k.ball("leaf", x + dx, -.3, .66, .2)
            k.ball("pink", x + dx, -.48, .76, .17)
