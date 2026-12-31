"""A builder's hard hat, between the ears."""


def draw(k):
    k.ball("red", 0, .5, 8.15, 1.15, .75, no_shadow=True)
    k.cyl("red", 0, .4, 7.95, 1.38, .25, no_shadow=True)
    k.box("cream", 0, -.72, 8.3, .45, .1, .65, no_shadow=True)
