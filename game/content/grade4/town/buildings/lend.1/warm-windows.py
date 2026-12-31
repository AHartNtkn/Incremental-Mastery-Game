"""Lamps lit inside, and a red sill under each window."""


def draw(k):
    for x in (-2.0, 2.0):
        k.box("yellow", x, -.15, 1.3, 1.3, .05, .9)
        k.box("cream", x, -.18, 1.3, .12, .05, .9)
        k.box("red", x, -.2, 1.36, 1.6, .2, .16)
