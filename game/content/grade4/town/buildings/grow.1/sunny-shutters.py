"""Sunny yellow shutters for the downstairs windows."""


def draw(k):
    for x in (-1.25, 1.25):
        for side in (-.5, .5):
            k.box("yellow", x + side, -.2, .62, .24, .12, 1.0)
            k.box("orange", x + side, -.23, 1.06, .24, .04, .14)
