"""Frog Pond: a rectangle of water with stepping stones the whole way round."""


def draw(k):
    x0, x1, y0, y1, z = .55, 2.3, 1.65, 2.65, 2.68
    k.box("water", (x0 + x1) / 2, y0, z, x1 - x0, y1 - y0, .05)
    for i in range(5):
        for y in (y0 - .12, y1 - .12):
            k.box("cream", x0 + i * (x1 - x0) / 4, y, z, .26, .24, .12)
    for i in (1, 2):
        for x in (x0, x1):
            k.box("cream", x, y0 + i * (y1 - y0) / 3 - .12, z, .26, .24, .12)
    k.ball("lightleaf", 1.1, 2.2, z + .35, .38, .85)          # the frog
    for dx in (-.24, .24):
        k.ball("lightleaf", 1.1 + dx, 2.15, z + .72, .2)
        k.ball("white", 1.1 + dx, 1.98, z + .78, .14)
        k.ball("black", 1.1 + dx, 1.85, z + .8, .08)
    k.ball("orange", 1.75, 2.1, z + .08, .2, .4)                # a fish
    k.ball("orange", 1.99, 2.1, z + .08, .12, .5)
