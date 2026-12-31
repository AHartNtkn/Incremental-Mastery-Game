"""Add up the digits: jars tip into one funnel, and all that they held stands in a single flask."""
import math


def draw(k):
    # the flask is the house
    k.cone("glass", 0, 2.4, 0, 3, 1.05, 3.8)
    k.cone("teal", 0, 2.4, .02, 3.02, 2.24, 1.5)
    k.cyl("glass", 0, 2.4, 3.8, 1.05, 1.1)
    k.cyl("white", 0, 2.4, 4.8, 1.25, .25)
    k.door(0, -.5, w=1.2, h=1.7, mat="purple")
    for side in (-1, 1):
        k.ball("lightleaf", side * 1.6, 1.1, 1.7, .22)
        k.ball("lightleaf", side * 1.05, .9, 2.25, .16)
    # the funnel, and three jars round it, each with its own number of drops
    k.cone("orange", 0, 2.4, 5, .5, 2.7, 1.9)
    k.cyl("orange", 0, 2.4, 6.9, 2.8, .25)
    k.cyl("black", 0, 2.4, 7.1, 2.4, .06)
    for i, (x, mat, n) in enumerate(((-1.5, "red", 3), (0, "yellow", 5), (1.5, "blue", 2))):
        y = 2.4 + .9 * math.cos(x)
        k.cyl("glass", x, y, 7.1, .62, 1.3)
        k.cyl(mat, x, y, 7.12, .66, .2 * n)
        k.cyl("lightwood", x, y, 8.4, .5, .3)
