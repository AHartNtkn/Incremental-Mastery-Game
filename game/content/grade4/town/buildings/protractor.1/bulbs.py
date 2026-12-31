"""Fairground bulbs all along the beam."""

def draw(k):
    for x in (-2.6, -1.8, -1.0, 1.0, 1.8, 2.6):
        k.disc("lamp", x, -.24, 7.98, .23, .1, no_shadow=True)
