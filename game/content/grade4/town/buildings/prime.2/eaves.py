"""Whipped cream eaves, scalloped, along the whole front of the roof."""


def draw(k):
    for x, y, z, w in ((0, -.18, 2.76, 4.34), (-2.95, .22, 2.14, 1.9), (2.95, .22, 2.14, 1.9)):
        k.box("cream", x, y, z + .08, w, .1, .26)
        n = round(w / .48)
        for i in range(n):
            k.disc("cream", x - w / 2 + (i + .5) * w / n, y, z + .08, .15, .1)
