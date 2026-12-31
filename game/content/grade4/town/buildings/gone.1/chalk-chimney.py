"""Chalk Chimney: a stick of chalk that gets shorter with every puff."""
LIFE = dict(does="wave", at=(.3, -1.0, 0), face="back")


def draw(k):
    x, y = -2.0, 1.7
    k.box("darkwood", x, y - .5, 6.55, 1.15, 1.0, .8)
    k.box("cream", x, y - .55, 7.35, 1.3, 1.1, .18)
    k.cyl("white", x, y, 7.5, .34, 2.1)                       # flat ended, as chalk is
    k.cyl("bluechalk", x, y, 7.9, .37, .6)                    # its paper wrapper
    for dx, z, r in ((.95, 9.35, .42), (1.7, 9.7, .3), (2.3, 9.95, .18)):
        k.ball("chalk", x + dx, y, z, r, no_shadow=True)
