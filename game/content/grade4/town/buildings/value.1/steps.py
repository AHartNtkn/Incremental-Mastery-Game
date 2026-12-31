"""The wide front steps, with a red carpet down the middle."""


def draw(k):
    for y, z, w in ((-1.0, 0, 6.4), (-.85, .3, 5.9)):
        k.box("chalk", 0, y, z, w, .15 if z else .3, .3)
        k.box("red", 0, y - .04, z, 1.5, .2 if z else .34, .34)
