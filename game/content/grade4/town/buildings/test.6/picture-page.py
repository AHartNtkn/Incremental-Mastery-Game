"""The left side of the calendar, with its picture page: a water lily."""
import math


def wing(k, s):
    """A side of the calendar house, from the ground to the red head: s is -1 for the left, 1 for the right."""
    x = 3.05 * s
    k.box("teal", x, 0, 0, 1.5, 3.0, 2.5)
    k.box("metal", x, -.04, 0, 1.5, .06, .5)
    k.box("white", x, -.15, 2.45, 1.5, 3.3, .3)
    k.window(x, 0, .72, .6, .95)
    k.box("cream", x, .3, 2.75, 1.5, 1.0, 3.2)
    k.box("white", x, .05, 2.75, 1.5, .3, 3.2)
    k.box("red", x, -.1, 5.85, 1.5, 1.0, 1.4)
    k.disc("black", x, -.14, 6.3, .2, .05)
    for i in range(36):
        a = 2 * math.pi * i / 36
        k.ball("metal", x + .17 * math.cos(a), -.3, 7.1 + .8 * math.sin(a), .11)


def draw(k):
    wing(k, -1)
    k.disc("water", -3.05, -.02, 4.3, .68, .05)
    k.disc("leaf", -3.05, -.08, 3.98, .5, .05)
    for dx, dz in ((-.3, .28), (.3, .28), (0, .46)):
        k.ball("pink", -3.05 + dx, -.2, 4.1 + dz, .24, 1.3)
    k.ball("yellow", -3.05, -.45, 4.2, .17)
