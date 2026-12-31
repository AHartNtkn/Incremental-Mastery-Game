"""A red front door with a round peephole."""


def draw(k):
    k.box("red", -2.85, -.17, 0, 1.2, .1, 1.8)
    k.disc("brass", -2.85, -.27, 1.3, .3, .1)
    k.disc("window", -2.85, -.3, 1.3, .18, .1)
    k.disc("yellow", -2.45, -.3, .8, .12, .1)
