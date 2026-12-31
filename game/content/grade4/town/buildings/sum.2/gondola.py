"""The great yellow car, with its red roof and two windows, carrying the 1."""
import math


def pill(k, mat, x, y, z, w, d, h, c, **kw):
    """A box with its corners cut off, seen from the front."""
    a, b = w / 2, h / 2
    planes = [((-1, 0, 0), a - x), ((1, 0, 0), x + a), ((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), -z), ((0, 0, 1), z + h)]
    r = math.sqrt(.5)
    for sx in (-1, 1):
        for sz in (-1, 1):
            planes.append(((sx * r, 0, sz * r), r * (sx * x + sz * (z + b) + a + b - c)))
    k.poly(mat, planes, (x - a, y, z), (x + a, y + d, z + h), **kw)


def draw(k):
    k.box("black", 0, .1, 7.2, .2, .15, .85)
    pill(k, "red", 0, .02, 6.95, 1.8, .75, .5, .24)
    pill(k, "yellow", 0, .06, 5.4, 2.4, .7, 1.65, .36, colour="#f9cc69")
    k.box("white", 0, -.02, 5.45, .8, .1, 1.5, text="1", ink="navy", letter=2)
    for x in (-.74, .74):
        k.box("cream", x, -.01, 5.86, .62, .08, 1.0)
        k.box("window", x, -.05, 5.96, .44, .06, .8)
