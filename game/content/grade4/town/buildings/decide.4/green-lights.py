"""The first two lamps light green: the same, the same, carry on to the right."""


def draw(k):
    for x in (-1.48, .12):
        k.disc("green", x, -.23, 2.34, .45, .1, no_shadow=True, colour="#8ee05a")
