"""Shaving Slide: one long curl off the sharpener, from a little landing down to the front yard."""
import math

LIFE = dict(does="slide", at=(-3.4, 1.0, 2.8), face="front")


def draw(k):
    # the landing on two pencil stilts, with a ladder
    k.pencil(-4.35, 1.6, 0, 3.35, "yellow", .2)
    k.pencil(-2.9, 1.6, 0, 3.35, "red", .18)
    k.box("lightwood", -3.6, .8, 2.6, 1.7, .9, .2)
    k.box("red", -3.6, .76, 2.56, 1.74, .08, .26)
    for i in range(5):
        k.box("darkwood", -3.0, 1.3, .35 + .5 * i, .5, .12, .14)
    k.box("red", -3.6, 1.7, 3.3, 1.7, .1, .14)
    for x in (-4.35, -2.9):
        k.box("red", x, 1.7, 2.85, .14, .1, .5)
    # the curl: a ribbon of wood with its paint along both edges
    for i in range(61):
        t = i / 60
        x = -3.88 + .34 * math.sin(t * math.pi * 1.6)
        y = .6 - 1.7 * t
        z = 2.65 - 2.55 * t ** .85
        k.box("bread", x, y, z, .62, .16, .12, colour="#ffeea2")
        for side in (-.34, .34):
            k.ball("red" if (i // 4) % 2 else "orange", x + side, y + .06, z + .16, .11)
