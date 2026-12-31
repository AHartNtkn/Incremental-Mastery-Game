"""The scissors' handles, painted cherry red."""
import math


def handles(k, mat, y):
    """The stems and finger rings of the great scissors, whose pivot is 6.7 up."""
    for side in (-1, 1):
        k.leaning(mat, side * .1, 6.7, side * .85, 8.6, y, .75, .4, no_shadow=True)
        pts = [(side * 1.0 + .65 * math.cos(2 * math.pi * i / 14), 9.45 + 1.15 * math.sin(2 * math.pi * i / 14)) for i in range(14)]
        for i in range(14):
            (a, b), (c, d) = pts[i], pts[(i + 1) % 14]
            k.leaning(mat, a, b, c, d, y, .6, .4, no_shadow=True)
            k.disc(mat, c, y, d, .3, .4, no_shadow=True)


def draw(k):
    handles(k, "red", -1.652)
