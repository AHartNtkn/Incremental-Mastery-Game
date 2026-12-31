"""Caterpillar Tunnel: the butterfly's little cousin, to crawl right through."""

LIFE = dict(does="crawl", at=(-4.0, .05, 0), face="back")


def draw(k):
    x = -4.0
    for i, (y, mat) in enumerate(((2.45, "lettuce"), (1.77, "yellow"))):
        k.ball(mat, x + (.02 if i else -.04), y, .52, .57)
    k.ball("lettuce", x, 1.02, .75, .62)
    k.disc("black", x, .33, .48, .26, .1, no_shadow=True)   # its mouth is the way in
    for side in (-1, 1):
        k.ball("white", x + side * .24, .43, 1.02, .19, no_shadow=True)
        k.ball("black", x + side * .23, .27, 1.08, .1, no_shadow=True)
        k.leaning("purple", x + side * .2, 1.25, x + side * .45, 2.0, .82, .14, .12, no_shadow=True)
        k.ball("pink", x + side * .46, .87, 2.05, .2, no_shadow=True)
