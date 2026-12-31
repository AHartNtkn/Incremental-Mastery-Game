"""Toadstools that popped up after the rain."""


def draw(k):
    for x, h, r in ((-3.75, .14, .36), (-2.9, .22, .42), (-2.05, .12, .34)):
        k.cyl("cream", x, -.72, 0, r * .4, h)
        k.cone("red", x, -.72, h, r, r * .35, .26)
        for dx, dz in ((-.45, .08), (.3, .18)):
            k.ball("white", x + dx * r, -.72 - r * .8, h + dz, .1)
