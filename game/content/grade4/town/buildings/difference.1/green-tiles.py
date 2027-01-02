"""Green tiles for the shop's bare front."""


def draw(k):
    for x in (-1.55, 1.55):
        k.box("greenblock", x, -.05, 0, 1.1, .06, 3.18)
