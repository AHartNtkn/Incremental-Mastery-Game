"""The giant pencil that is striking off the bottom nought."""
import math


def draw(k):
    x1, z1 = 1.74, 3.36 + .59
    L = math.hypot(2.13, 1.4)
    ux, uz = 2.13 / L, 1.4 / L
    at = lambda d: (x1 + ux * d, z1 + uz * d)
    seg = lambda mat, a, b, t: k.leaning(mat, *at(a), *at(b), -.45, t, .3)
    seg("red", 0, .3, .34)
    for i, t in enumerate((.4, .58, .76, .94)):
        seg("bread", .16 + i * .12, .16 + (i + 1) * .12, t)
    seg("red", .63, 1.6, 1.0)
    seg("metal", 1.58, 1.84, 1.06)
    seg("pink", 1.82, 2.08, 1.0)
