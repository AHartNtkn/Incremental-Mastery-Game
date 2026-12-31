"""A train of blocks, with a load of rods."""


def draw(k):
    k.box("lightwood", 0, .8, .25, 6.6, 1.5, .25)
    for x in (-2.7, -1.5, -.1, 1, 2.1, 2.9):
        k.disc("black", x, .66, .36, .36, .14)
    k.box("redblock", -2.2, .9, .5, 1.75, 1.3, .9)
    k.box("blueblock", -2.7, .9, 1.4, .9, 1.3, 1)
    k.box("yellow", -2.7, .7, 2.4, 1.2, 1.7, .2)
    k.cyl("green", -1.7, 1.5, 1.4, .26, .8)
    k.box("yellowblock", .4, .9, .5, 1.75, 1.3, .7)
    for y in (1.1, 1.5, 1.9):
        k.rod("greenblock", 2.5, y, .75, .24, 1.7)
    for y in (1.3, 1.7):
        k.rod("greenblock", 2.5, y, 1.15, .24, 1.7)
