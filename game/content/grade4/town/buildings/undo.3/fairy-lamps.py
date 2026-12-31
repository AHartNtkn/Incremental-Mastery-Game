"""Undo multiplying: a row of little lamps under the roof."""


def draw(k):
    for x in (-3.15, -2.1, -1.05, 0, 1.05, 2.1, 3.15):
        k.ball("lamp", x, -.18, 3.06, .18)
