"""Frog Pond: a rectangle of water with stepping stones the whole way round."""
LIFE = dict(does="feed fish", at=(.0, 1.6, 2.68), face="right")


def draw(k):
    x0, x1, y0, y1, z = .55, 2.3, 1.55, 2.75, 2.68
    k.box("water", (x0 + x1) / 2, y0, z, x1 - x0, y1 - y0, .05)
    for i in range(5):
        for y in (y0 - .12, y1 - .12):
            k.box("cream", x0 + i * (x1 - x0) / 4, y, z, .26, .24, .12)
    for i in (1, 2):
        for x in (x0, x1):
            k.box("cream", x, y0 + i * (y1 - y0) / 3 - .12, z, .26, .24, .12)
    k.ball("lightleaf", 1.1, 2.0, z + .35, .38, .85)          # the frog
    for dx in (-.24, .24):
        k.ball("lightleaf", 1.1 + dx, 1.95, z + .72, .2)
        k.ball("white", 1.1 + dx, 1.78, z + .78, .14)
        k.ball("black", 1.1 + dx, 1.65, z + .8, .08)
    k.ball("orange", 1.75, 1.9, z + .08, .2, .4)                # a fish
    k.ball("orange", 1.99, 1.9, z + .08, .12, .5)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
