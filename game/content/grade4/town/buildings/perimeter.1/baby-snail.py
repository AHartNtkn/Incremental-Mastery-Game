"""Baby Snail: following the big one round, a side behind, in a bright red shell."""


def draw(k):
    x, y, z = 1.45, .15, 2.6
    for i in range(7):
        k.ball("cheese", x - .65 + i * .22, y, z + .15, .21, .75)
    k.ball("cheese", x + .82, y - .05, z + .45, .36)
    for dx in (-.2, .24):
        k.box("cheese", x + .82 + dx, y - .1, z + .6, .12, .12, .36)
        k.ball("white", x + .82 + dx, y - .1, z + 1.05, .2)
        k.ball("black", x + .86 + dx, y - .3, z + 1.1, .1)
    cx = x - .15
    k.disc("red", cx, y - .25, z + .68, .62, .45)
    k.disc("yellow", cx + .04, y - .33, z + .66, .42, .1)
    k.disc("red", cx + .08, y - .4, z + .65, .24, .1)
    k.disc("yellow", cx + .08, y - .47, z + .65, .1, .1)
