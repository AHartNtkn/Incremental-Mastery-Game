"""Shiny red double doors with brass handles."""


def draw(k):
    k.box("red", 0, -.18, 0, 1.2, .1, 1.8)
    k.box("cream", 0, -.2, 0, .1, .1, 1.8)
    for x in (-.25, .25):
        k.ball("lamp", x, -.24, .9, .11)
