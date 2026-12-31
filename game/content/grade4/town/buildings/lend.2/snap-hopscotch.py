"""Snap Hopscotch: a hopscotch by the door drawn like the bar, one big square to jump on and then four little ones."""

LIFE = dict(does="hopscotch", at=(1.0, -.7, 0), face="right")


def draw(k):
    flat = dict(colour="#8b5846", no_shadow=True)
    k.box("blue", 1.95, -1.18, 0, 2.14, 1.12, .05)
    k.box("cocoa", 1.46, -1.08, .05, .94, .92, .03, **flat)
    for x in (2.27, 2.76):
        for y in (-1.09, -.52):
            k.box("cocoa", x, y, .05, .39, .36, .03, **flat)
    k.ball("pink", 1.4, -.7, .16, .14)   # the throwing stone
