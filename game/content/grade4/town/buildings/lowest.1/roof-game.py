"""A huge cross and a huge nought painted on the roof."""
import math


def draw(k):
    for angle in (math.pi / 4, -math.pi / 4):
        k.turned("red", -1.88, 1.55, 7.56, 1.35, .26, .03, angle)
    for i in range(40):
        t = i / 40 * 2 * math.pi
        k.box("blue", 1.08 + .4 * math.cos(t), 1.55 + .52 * math.sin(t) - .11, 7.56, .22, .22, .03)
