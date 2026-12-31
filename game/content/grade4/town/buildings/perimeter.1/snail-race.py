"""Snail Race: a racing table with a rectangle of track, once round and first home wins."""
LIFE = dict(does="race snails", at=(2.3, -.2, 0), face="front")


def draw(k):
    x0, x1, y0, y1, z = 1.35, 3.35, -1.0, -.25, .55
    for x in (x0 + .15, x1 - .15):
        k.box("darkwood", x, y0 + .1, 0, .16, .16, z)
    k.box("cream", (x0 + x1) / 2, y0, z, x1 - x0, y1 - y0, .2)          # the track
    k.box("lightleaf", (x0 + x1) / 2, y0 + .24, z + .2, x1 - x0 - .6, y1 - y0 - .48, .02)
    for x, y, shell in ((1.55, -.93, "red"), (2.55, -.42, "blue")):
        for i in range(3):
            k.ball("cheese", x + i * .15, y, z + .3, .11)
        k.ball("cheese", x + .42, y, z + .48, .14)
        k.ball("black", x + .48, y - .14, z + .66, .07)
        k.disc(shell, x + .02, y - .18, z + .54, .28, .2)
        k.disc("white", x + .04, y - .24, z + .54, .1, .1)
    k.box("black", 3.28, -.4, z, .1, .1, 1.0)   # the flag at the line
    k.box("white", 3.05, -.4, z + .62, .4, .08, .38)
    k.box("red", 3.15, -.44, z + .81, .2, .04, .19)
    k.box("red", 2.95, -.44, z + .62, .2, .04, .19)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
