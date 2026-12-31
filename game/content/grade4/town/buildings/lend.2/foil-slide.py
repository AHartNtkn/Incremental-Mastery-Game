"""Foil Slide: a wafer tower with a striped wrapper roof at the end of the house, and a winding slide of smoothed foil."""
import math

LIFE = dict(does="slide", at=(3.9, 2.45, 3.2), face="front")
X = 3.9


def draw(k):
    for dx in (-.57, .57):
        for y in (2.2, 3.0):
            k.box("wood", X + dx, y, 0, .24, .22, 3.0)
    for z in (.9, 1.9):
        k.box("wood", X, 2.25, z, 1.2, .1, .16)
    k.box("lightwood", X, 2.15, 3.0, 1.34, 1.15, .2)
    # its roof, high enough to stand under
    for dx in (-.56, .56):
        k.box("cream", X + dx, 3.0, 3.2, .12, .12, 2.3)
    k.pyramid("red", X, 2.35, 5.4, 1.45, 1.0, .9)
    k.box("yellow", X, 2.33, 5.32, 1.48, 1.04, .14)
    k.box("black", X, 2.85, 6.25, .1, .1, .6)
    k.box("yellow", X + .3, 2.85, 6.55, .5, .08, .3)
    # the slide: an S from the tower's floor to the ground, red rails along both sides
    n = 60
    for i in range(n + 1):
        t = i / n
        x = X + .26 * math.sin(t * math.pi * 2)
        y = 2.2 - 1.35 * t
        z = .2 + 3.0 * (1 - t) ** 1.5
        k.box("metal", x, y - .1, z - .14, .66, .2, .14, colour="#e6e3e3")
        for side in (-.36, .36):
            k.ball("red", x + side, y, z + .04, .13)
