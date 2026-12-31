"""Two great rings that hold the calendar's pages."""
import math


def draw(k):
    for x in (-2.0, 2.0):
        k.disc("black", x, -.14, 6.3, .2, .05)
        for i in range(36):
            a = 2 * math.pi * i / 36
            k.ball("metal", x + .17 * math.cos(a), -.3, 7.1 + .8 * math.sin(a), .11)
