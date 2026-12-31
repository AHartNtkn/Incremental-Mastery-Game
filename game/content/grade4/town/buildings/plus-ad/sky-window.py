"""The top of the round house painted white, with a great round window."""
import math


def draw(k):
    circle = [((math.cos(t), 0, math.sin(t)), 2.0 + 1.3 * math.sin(t)) for t in (math.radians(7.5 * i) for i in range(25))]
    k.poly("white", circle + [((0, 0, -1), -2.18), ((0, -1, 0), -.2), ((0, 1, 0), .3)], (-2.0, .2, 2.18), (2.0, .3, 3.31))
    k.disc("red", 0, .09, 2.7, .57, .11)
    k.disc("window", 0, .04, 2.7, .4, .06)
    k.box("cream", 0, .01, 2.3, .11, .05, .8)
    k.box("cream", 0, .01, 2.65, .8, .05, .11)
