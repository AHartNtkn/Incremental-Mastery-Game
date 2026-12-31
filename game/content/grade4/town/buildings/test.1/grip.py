"""A red leather grip with brass bands on the handle."""


def draw(k):
    at = lambda t: (3.5 + 1.85 * t, 2.1 - 1.95 * t)
    k.leaning("red", *at(.3), *at(.98), -1.32, .87, .6)
    for t in (.3, .6, .9):
        k.leaning("yellow", *at(t), *at(t + .08), -1.34, .9, .6)
