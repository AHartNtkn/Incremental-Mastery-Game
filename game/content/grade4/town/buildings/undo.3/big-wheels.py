"""Undo multiplying: four big wheels."""


def draw(k):
    for x in (-3.0, -1.7, 1.7, 3.0):
        k.disc("black", x, -.17, .55, .55, .4)
        k.disc("metal", x, -.24, .55, .24, .1)
