"""The baker's giant whisk, standing by the right wall."""
import math


def draw(k):
    x, y = 3.52, -.5
    k.cyl("red", x, y, 0, .18, .9)
    k.cyl("metal", x, y, .9, .22, .22)
    for wide in (.4, .17):
        for i in range(48):
            a = 2 * math.pi * i / 48
            k.ball("metal", x + wide * math.sin(a), y, 1.85 - .75 * math.cos(a), .075)
