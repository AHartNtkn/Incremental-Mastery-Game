"""Measuring Wheel: roll it round anything to find how far round it is. It waits by the door."""
LIFE = dict(does="measure", out=True)


def draw(k):
    x, y, r = -3.05, -1.2, .63
    k.disc("navy", x, y, r, r, .2)
    k.disc("white", x, y - .06, r, .5, .1)
    for w, h in ((.9, .1), (.1, .9)):
        k.box("red", x, y - .1, r - h / 2, w, .06, h)
    k.disc("yellow", x, y - .15, r, .17, .1)
    k.leaning("darkwood", x, r, x + .85, .95, y - .2, .22, .14)
    k.box("red", x + .95, y - .2, .88, .36, .14, .22)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
