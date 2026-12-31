"""Pencil Patch: a roof bed where new pencils come up, four red and two yellow."""

LIFE = dict(does="water", at=(-.85, 1.45, 6.76), face="left")


def draw(k):
    k.box("lightwood", -1.85, 1.7, 6.76, 1.4, 1.9, .3)
    k.box("soil", -1.85, 1.8, 7.06, 1.2, 1.7, .08)
    for y, row in ((3.0, ("red", "red", "red")), (1.9, ("red", "yellow", "yellow"))):
        for i, mat in enumerate(row):
            x = -2.25 + .4 * i
            colour = "#ff8a60" if mat == "red" else "#ffdd00"
            k.box(mat, x, y, 7.1, .3, .2, .6, colour=colour, no_shadow=True)
            k.gable("bread", x, y, 7.7, .3, .2, .35)
            k.gable("black", x, y - .02, 7.88, .14, .2, .18)
            k.ball("lightleaf", x - .12, y - .1, 7.16, .12)
