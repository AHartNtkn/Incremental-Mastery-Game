"""A roof to park on, two cars behind the counter."""
import math

def car(k, x, z, dx, dz, y=-.12, mat="blueblock"):
    L = math.hypot(dx, dz)
    ux, uz = dx / L, dz / L
    nx, nz = (-uz, ux) if ux > 0 else (uz, -ux)
    def at(s, h):
        return x + ux * s + nx * h, z + uz * s + nz * h
    def bar(m, s0, s1, h0, h1, front, depth):
        (a, b), (c, d) = at(s0, (h0 + h1) / 2), at(s1, (h0 + h1) / 2)
        k.leaning(m, a, b, c, d, front, h1 - h0, depth)
    bar(mat, -.95, .9, .2, .68, y, .7)
    bar(mat, .9, 1.15, .2, .62, y, .7)
    bar(mat, 1.15, 1.28, .24, .5, y, .7)
    bar(mat, -.62, .42, .66, 1.22, y + .02, .66)
    bar("glass", -.42, .28, .76, 1.08, y - .03, .06)
    bar("lamp", 1.0, 1.24, .34, .54, y - .05, .08)
    for s in (-.55, .62):
        a, b = at(s, .24)
        k.disc("black", a, y - .12, b, .3, .15)
        k.disc("cream", a, y - .17, b, .12, .06)


def draw(k):
    k.box("cream", 0, .5, 6.55, 6.5, 1.8, .25)
    k.box("metal", 0, .65, 6.8, 6.1, 1.5, .04)
    for x in (-2.35, 2.35):
        k.box("blueblock", x, 1.0, 7.02, 1.2, .9, .6)
        k.box("blueblock", x, 1.25, 7.62, .9, .65, .55)
        k.box("glass", x, 1.21, 7.7, .65, .05, .35)
        for side in (-1, 1):
            k.box("black", x + side * .42, .96, 6.82, .3, .3, .35)
            k.box("lamp", x + side * .35, .96, 7.2, .22, .05, .22)
