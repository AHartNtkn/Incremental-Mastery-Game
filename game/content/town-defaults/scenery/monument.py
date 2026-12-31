"""A star on a plinth."""
import math


def draw(k):
    k.box("cream", 0, .4, 0, 4.4, 3.4, .4)
    k.box("white", 0, .9, .4, 3, 2.4, 1.8)
    k.box("cream", 0, .7, 2.2, 3.4, 2.8, .3)
    for i in range(5):
        a = math.pi / 2 + i * 2 * math.pi / 5
        k.leaning("yellow", 0, 4.6, 1.9 * math.cos(a), 4.6 + 1.9 * math.sin(a), 1.9, .6, .6)
    k.ball("yellow", 0, 2.2, 4.6, .85)
