"""Tip-Top Flag: flying from the very point, two stripes red and one yellow."""

LIFE = dict(does="admire", at=(-.2, -1.2, 0), face="back")


def draw(k):
    k.box("black", 0, 2.55, 9.6, .2, .2, 2.0)
    for mat, colour, z in (("red", "#ff8a60", 11.05), ("red", "#ff8a60", 10.65), ("yellow", "#ffdd00", 10.25)):
        for i in range(13):
            k.box(mat, .15 + .1 * i, 2.54, z + (.1 if 4 <= i < 9 else 0), .1, .08, .4, colour=colour)
    k.ball("brass", 0, 2.6, 11.65, .2)
