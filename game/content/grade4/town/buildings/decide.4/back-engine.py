"""The upper train's grand steam engine."""


def draw(k):
    y, z = 3.75, 4.66
    for x, r in ((-3.93, .3), (-2.93, .36)):
        k.disc("black", x, y - .04, z + .38, r, .2)
        k.disc("brass", x, y - .1, z + .38, .12, .1)
    k.box("red", -3.45, y - .04, z + .36, 2.1, .9, .34)
    k.rod("green", -3.85, y + .4, z + 1.15, .55, 1.3)
    k.box("brass", -4.05, y - .18, z + .66, .18, .9, 1.02)
    k.box("brass", -3.45, y - .18, z + .66, .18, .9, 1.02)
    k.box("green", -2.83, y, z + .5, .95, .85, 1.55)
    k.box("cream", -2.83, y - .07, z + 1.1, .68, .1, .78)
    k.box("window", -2.83, y - .14, z + 1.18, .46, .1, .62)
    k.box("red", -2.83, y - .1, z + 2.0, 1.25, 1.0, .3)
    k.box("black", -4.15, y + .2, z + 1.55, .34, .4, .6)
    k.box("red", -4.15, y + .14, z + 2.1, .66, .5, .28)
