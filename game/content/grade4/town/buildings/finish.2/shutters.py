"""A red shutter at each side of both windows."""


def draw(k):
    for x in (-1.55, 1.55):
        for side in (-.66, .66):
            k.box("red", x + side, -.1, .72, .28, .08, 1.18)
