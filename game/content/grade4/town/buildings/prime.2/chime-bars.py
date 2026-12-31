"""Glass Xylophone: glass bars, 2, 3, 5 and 7 long, for making music."""

LIFE = dict(does="play xylophone", at=(-3.75, -.35, 0), face="back")


def draw(k):
    for x in (-4.5, -3.0):
        k.box("darkwood", x, 0, 0, .18, .9, .75)
    k.box("lightwood", -3.75, .05, .5, 1.7, .2, .25)
    for i, (mat, n) in enumerate((("pink", 2), ("yellow", 3), ("lightleaf", 5), ("blue", 7))):
        x, long = -4.32 + i * .38, n * .2
        k.box(mat, x, .5 - long / 2, .75, .28, long, .18)
        k.ball("white", x, .5, .96, .07)
    k.leaning("wood", -3.15, .8, -2.95, 1.55, -.2, .11, .1)
    k.ball("red", -2.95, -.2, 1.6, .17)
