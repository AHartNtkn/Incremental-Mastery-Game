"""Painted Window: a bright flowery border painted right round it, and the paint pots left out."""
LIFE = dict(does="paint", at=(-2.0, -.55, 0), face="back")


def draw(k):
    x = -2.0
    for z, h in ((.56, .24), (1.8, .34)):
        k.box("blue", x, -.22, z, 1.56, .1, h)
    for dx in (-.64, .64):
        k.box("blue", x + dx, -.22, .7, .28, .1, 1.1)
    for dx in (-.64, 0, .64):
        k.ball("yellow", x + dx, -.32, 1.98, .21)
        k.ball("red", x + dx, -.52, 2.0, .09)
    for dx in (-.66, .66):
        k.ball("yellow", x + dx, -.32, 1.25, .17)
    k.cyl("metal", -1.45, -.55, 0, .22, .38)
    k.cyl("blue", -1.45, -.55, .38, .2, .05)
    k.leaning("wood", -1.45, .4, -1.2, .85, -.6, .1, .08)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
