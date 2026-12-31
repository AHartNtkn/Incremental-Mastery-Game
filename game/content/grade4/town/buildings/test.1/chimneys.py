"""Two chimneys, side by side."""


def draw(k):
    for x in (-3.18, -2.52):
        k.box("terracotta", x, 2.2, 6.0, .5, .6, 1.6)
        k.box("darkwood", x, 2.15, 7.6, .62, .7, .25)
