"""A big magnet, and the pins it has gathered."""
import math


def draw(k):
    for i in range(15):
        a = math.pi * i / 14
        k.ball("red", 1.5 * math.cos(a), 2, 1.9 + 1.5 * math.sin(a), .5)
    for side in (-1, 1):
        k.cyl("red", side * 1.5, 2, .7, .5, 1.3)
        k.cyl("metal", side * 1.5, 2, 0, .54, .8)
        k.bush(side * 3.1, 1.2, mat="leaf" if side > 0 else "lightleaf")
    for x, y in ((-.5, .5), (.2, .9), (.8, .4), (-1.3, .7)):
        k.rod("metal", x, y, .1, .1, .7)
