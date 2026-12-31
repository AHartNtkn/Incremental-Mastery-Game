"""A huge cross and a huge nought painted on the roof."""
import math


def draw(k):
    for angle in (math.pi / 4, -math.pi / 4):
        k.turned("red", -2.0, 1.55, 7.56, 1.0, .26, .03, angle)
    for i in range(40):
        t = i / 40 * 2 * math.pi
        k.box("blue", .3 + .34 * math.cos(t), 1.55 + .56 * math.sin(t) - .08, 7.56, .16, .16, .03)
