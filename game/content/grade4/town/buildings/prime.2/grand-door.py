"""A taller double door in a gold frame."""


def draw(k):
    k.box("yellow", 0, -.19, .2, 1.8, .1, 2.15)
    k.box("red", 0, -.24, .2, 1.45, .1, 1.92)
    k.box("darkwood", 0, -.27, .2, .12, .04, 1.92)
    for x in (-.25, .25):
        k.box("yellow", x, -.28, .9, .14, .04, .2)
