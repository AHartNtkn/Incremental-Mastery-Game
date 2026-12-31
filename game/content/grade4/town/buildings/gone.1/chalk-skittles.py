"""Chalk Skittles: knock some over, then count what fell to know what stands."""
LIFE = dict(does="skittles", at=(-.8, -.85, 0), face="left")


def draw(k):
    for x, y, mat in ((-2.65, -.6, "red"), (-1.95, -.75, "yellow")):
        k.cone("white", x, y, 0, .3, .14, .9)
        k.cyl(mat, x, y, .62, .2, .2)
        k.ball("white", x, y, 1.15, .24)
    k.ball("navy", -1.25, -.8, .34, .34)
