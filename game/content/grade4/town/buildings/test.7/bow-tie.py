"""A great yellow bow tie with orange dots under its chin."""


def draw(k):
    y, v = -1.1, 5.48
    for side in (-1, 1):
        for i in range(12):
            t = i / 11
            for dv in (-1, -.5, 0, .5, 1):
                x, h = side * (.2 + .9 * t), v + dv * (.08 + .28 * t)
                k.ball("yellow", x, y, h - y, .14, no_shadow=True)
        k.ball("orange", side * .85, y - .2, v + .12 - y + .2, .15, no_shadow=True)
        k.ball("orange", side * .55, y - .2, v - .15 - y + .2, .11, no_shadow=True)
    k.ball("orange", 0, y - .15, v - y + .15, .3, no_shadow=True)
