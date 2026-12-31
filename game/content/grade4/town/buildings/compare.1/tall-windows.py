"""Tall round-topped windows, floor matching floor."""


def draw(k):
    for x, n in ((-2.55, 3), (2.55, 2)):
        for i in range(1, n):
            y, z = i * .1, i * 2.2 + .78
            for a in (x - .65, x + .65):
                k.disc("cream", a, y - .09, z + .82, .5, .08)
                k.box("cream", a, y - .09, z - .12, 1.0, .1, .94)
                k.box("window", a, y - .17, z, .7, .1, .82)
                k.disc("window", a, y - .17, z + .82, .35, .08)
