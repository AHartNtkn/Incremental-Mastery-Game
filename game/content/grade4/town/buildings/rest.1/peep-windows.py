"""A big round porthole with a red rim high at each end of the house."""


def draw(k):
    for s in (-1, 1):
        k.disc("red", s * 4.95, -.2, 2.95, .72, .1)
        k.disc("cream", s * 4.95, -.26, 2.95, .56, .1)
        k.disc("window", s * 4.95, -.32, 2.95, .4, .1)
        k.box("cream", s * 4.95, -.36, 2.55, .12, .06, .8)
