"""Cicada Tree: these cicadas come out only every 17 years, a number nothing splits."""

LIFE = dict(does="listen", at=(-3.35, 1.4, 0), face="left")


def cicada(k, x, y, z):
    for side in (-1, 1):
        k.leaning("white", x + side * .08, z + .1, x + side * .5, z - .62, y - .1, .27, .1, no_shadow=True)
    k.ball("black", x, y - .15, z - .15, .18, 1.9)
    k.ball("black", x, y - .25, z + .27, .22)
    for side in (-1, 1):
        k.ball("orange", x + side * .24, y - .45, z + .36, .11)


def draw(k):
    x, y = -3.65, 2.6
    k.cyl("wood", x, y, 0, .3, 4.2)
    for dx, dy, z, r, mat in ((0, 0, 5.6, 1.05, "lightleaf"), (-.15, -.3, 6.65, .75, "lightleaf"), (.05, .2, 4.65, .9, "leaf")):
        k.ball(mat, x + dx, y + dy, z, r)
    for a, z in ((-.35, 6.45), (.3, 5.3)):
        cicada(k, x + a, y - 1.3, z)
    k.box("white", x, y - .55, 1.9, 1.6, .14, 1.55, text="17", ink="black", letter=2)
