"""A broad band of pink chalk shingles along each slope of the great roof."""


def draw(k):
    for s in (-1, 1):
        a = 2.9
        while a > 1.2:   # short overlapping strokes, so that it reads as one band with a scalloped edge
            k.ball("pinkchalk", s * a, 2.5, 9.45 - a * .875, .28, no_shadow=True)
            a -= .2
