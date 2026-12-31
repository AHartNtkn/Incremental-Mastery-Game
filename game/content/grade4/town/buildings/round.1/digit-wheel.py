"""Digit Wheel: ten seats for the ten digits, 0 to 4 green (they stay) and 5 to 9 red (they round up)."""
import math

LIFE = dict(does="spin the wheel", at=(-3.0, 1.6, 2.5), face="back")
X, Y, Z, R = -3.0, 2.0, 6.4, 1.35


def draw(k):
    for foot in (-.55, -.1):   # the stand, left of the wagon on the track
        k.leaning("cream", X + foot, 2.5, X, Z, Y + .1, .24, .2)
    k.box("darkwood", X - .35, Y - .2, 2.5, .8, .8, .2)
    n = 60
    for i in range(n):   # the rim
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        k.leaning("cream", X + R * math.sin(a), Z + R * math.cos(a), X + R * math.sin(b), Z + R * math.cos(b), Y, .16, .14)
    for i in range(10):
        a = 2 * math.pi * (i + .5) / 10
        x, z = X + R * math.sin(a), Z + R * math.cos(a)
        k.leaning("metal", X, Z, x, z, Y + .05, .1, .08)
        k.disc("green" if i < 5 else "red", x, Y - .3, z, .34, .28)
        k.disc("cream", x, Y - .34, z, .12, .05)
    k.disc("yellow", X, Y - .35, Z, .38, .3)
