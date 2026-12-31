"""A wide white dish for the house to sit in."""
import math


def draw(k):
    planes = [((math.cos(a), math.sin(a), 0), math.sin(a) * 2.4 + 3.05) for a in (2 * math.pi * (i + .5) / 48 for i in range(48))]
    planes += [((-1, 0, 0), 2.15), ((1, 0, 0), 2.15), ((0, 1, 0), 2.4), ((0, 0, -1), 0), ((0, 0, 1), .22)]
    k.poly("white", planes, (-2.4, -.8, 0), (2.4, 2.4, .22))
