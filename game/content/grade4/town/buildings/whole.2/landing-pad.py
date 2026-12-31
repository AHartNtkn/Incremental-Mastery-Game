"""A paved landing pad with a great H."""


def draw(k):
    x, y = -2.45, -1.05
    k.box("metal", x, -1.95, 0, 2.9, 1.75, .04)
    k.cyl("yellow", x, y, 0, .84, .07)
    k.cyl("black", x, y, 0, .66, .09)
    for dx in (-.3, .3):
        k.box("white", x + dx, y - .4, 0, .18, .8, .12)
    k.box("white", x, y - .09, 0, .6, .18, .12)
