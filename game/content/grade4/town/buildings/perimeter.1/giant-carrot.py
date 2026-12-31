"""Giant Carrot: half pulled, and far too big for its little bed, which is still fenced all the way round."""
LIFE = dict(does="tug carrot", at=(3.35, -1.15, 0), face="right")


def draw(k):
    x0, x1, y0, y1 = 3.66, 4.68, -.85, .35
    k.box("soil", (x0 + x1) / 2, y0, 0, x1 - x0, y1 - y0, .14)
    for i in range(14):   # the root, from its tip up to its broad shoulder, leaning
        t = i / 13
        k.ball("orange", 3.95 + .27 * t, -.25, .3 + 1.2 * t, .12 + .32 * t)
    for dx, z in ((-.04, .72), (.1, 1.1)):
        k.box("terracotta", 4.06 + dx, -.7, z, .26, .06, .1)
    for dx, h, r in ((-.2, 1.95, .18), (.28, 2.0, .18), (.06, 2.12, .2)):
        k.ball("leaf" if dx < 0 or dx > .2 else "lightleaf", 4.22 + dx, -.25, h, r, 1.8)
    for y in (y0, y1 - .08):
        k.box("white", (x0 + x1) / 2, y, .16, x1 - x0, .08, .1)
    for x in (x0 + .06, x1 - .06):
        for y in (y0 - .03, y1 - .1):
            k.box("white", x, y, 0, .12, .12, .4)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
