"""Undo multiplying: two round headlamps."""


def draw(k):
    for x in (-3.46, 3.46):
        k.disc("metal", x, -.14, 1.45, .36, .14)
        k.ball("lamp", x, -.18, 1.45, .25)
