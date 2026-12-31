"""Border Painting: a big easel with a rectangle's border half done, the long sides red and the short sides blue."""


def draw(k):
    x, y = -5.0, -1.55
    for dx in (-.75, .75):
        k.leaning("darkwood", x + dx * 1.15, 0, x + dx * .55, 2.45, y + .15, .18, .14)
    k.box("darkwood", x, y - .1, .42, 1.9, .3, .16)
    k.box("white", x, y, .58, 1.8, .1, 1.8)
    k.box("red", x, y - .06, 2.0, 1.5, .06, .24)        # two long sides, red
    k.box("red", x, y - .06, .76, 1.5, .06, .24)
    k.box("blue", x - .63, y - .1, .76, .24, .06, 1.48)  # one short side, blue
    k.box("blue", x + .63, y - .1, .76, .24, .06, .62)   # and the other half painted
    k.ball("yellow", x, y - .1, 1.48, .26)
    for px, mat in ((-.45, "red"), (.25, "blue")):
        k.cyl("metal", x + px, y - .24, 0, .2, .3)
        k.cyl(mat, x + px, y - .24, .3, .18, .05)
