"""Brass weights, from the largest down."""


def draw(k):
    k.box("lightwood", 0, .8, 0, 7, 2, .4)
    for x, r in ((-2.4, 1), (-.4, .8), (1.2, .62), (2.4, .46), (3.1, .3)):
        k.cyl("brass", x, 1.8, .4, r, r * 1.6)
        k.cyl("brass", x, 1.8, .4 + r * 1.6, r * .4, r * .4)
        k.ball("brass", x, 1.8, .4 + r * 2.3, r * .5)
