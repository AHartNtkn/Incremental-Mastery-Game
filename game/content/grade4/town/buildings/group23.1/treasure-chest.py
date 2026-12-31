"""A sunken treasure chest, brought up and left open beside the pool."""


def draw(k):
    x, y = 1.15, -1.95
    k.box("red", x, y, 0, 1.3, .65, .4)
    k.box("brass", x, y - .02, .28, 1.34, .69, .12)
    k.box("black", x, y + .08, .4, 1.1, .5, .03)
    for dx in (-.34, 0, .34):
        k.ball("lamp", x + dx, y + .28, .48, .18)
    k.box("red", x, y + .6, .36, 1.3, .14, .4)
    k.box("brass", x, y + .59, .66, 1.34, .16, .1)
    k.box("brass", x, y - .04, .08, .2, .04, .24)
