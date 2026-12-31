"""Snip Table: fold the paper, cut half a heart, and open a whole one."""

LIFE = dict(does="cut hearts", at=(3.35, .2, 0), face="right")

HEART = (".XX...XX.", "XXXX.XXXX", "XXXXXXXXX", "XXXXXXXXX", ".XXXXXXX.", "..XXXXX..", "...XXX...", "....X....")


def draw(k):
    x = 4.05
    for side in (-.4, .4):
        k.box("darkwood", x + side, .9, 0, .16, .3, .65)
    k.box("lightwood", x, .8, .65, 1.2, .6, .16)
    k.box("white", x, 1.1, .81, 1.2, .1, 1.62)   # the sheet, stood up to show
    for r, row in enumerate(HEART):
        z = 2.14 - .142 * r
        for i, c in enumerate(row):
            if c == "X":
                k.box("red", x + (i - 4) * .1, 1.04, z, .1, .06, .142, no_shadow=True)
    for z in (.9, 2.2):   # the fold it was cut on
        k.box("metal", x, 1.04, z, .1, .06, .16, no_shadow=True)
