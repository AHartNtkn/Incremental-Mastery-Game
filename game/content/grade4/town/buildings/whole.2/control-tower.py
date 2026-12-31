"""The tall control tower with its glass lookout."""


def draw(k):
    x = 3.15
    k.cyl("white", x, .7, 0, .72, 3.5)
    for z in (1.15, 2.55):
        k.cyl("red", x, .7, z, .74, .3)
    k.box("window", x, -.1, .35, .5, .1, .65)
    k.box("window", x, -.1, 1.7, .5, .1, .65)
    k.cyl("metal", x, .7, 3.5, .85, .2)
    k.cyl("window", x, .7, 3.7, .76, .95)
    for dx in (-.35, .35):
        k.box("white", x + dx, -.1, 3.7, .12, .1, .95)
    k.cone("red", x, .7, 4.65, .85, .12, .8)
    k.ball("yellow", x, .7, 5.55, .22)
