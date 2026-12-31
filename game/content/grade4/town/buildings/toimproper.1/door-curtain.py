"""A red split curtain over the door."""


def draw(k):
    k.box("darkwood", 0, -.34, 1.92, 1.6, .14, .14)
    for x in (-.48, 0, .48):
        k.box("red", x, -.32, 1.05, .44, .1, .9)
        k.disc("white", x, -.36, 1.55, .13, .06)
