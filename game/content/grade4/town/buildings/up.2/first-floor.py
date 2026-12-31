"""A red floor slots into the frame, with a ramp and a car climbing it."""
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

def ramp(k, z0, way, rise=1.0, half=2.95, mat="cream", rail=True, front=-.2):
    a, l = math.atan2(rise, 2 * half), math.hypot(rise, 2 * half)
    n = (-way * math.sin(a), 0, math.cos(a))
    up = .16 if rail else .12
    k.leaning(mat, -way * half, z0 + up, way * half, z0 + rise + up, front, .5, .06)
    if not rail:
        return
    k.leaning("lamp", -way * half, z0 + .68, way * half, z0 + rise + .68, .2, .16, .06)
    for t in (.02, .34, .66, .98):
        x = -way * half + way * 2 * half * t
        k.box("lamp", x, .2, z0 + rise * t, .14, .1, .68)
def on(z0, way, x, rise=1.0, half=2.95):
    return z0 + rise * (way * x + half) / (2 * half)


def draw(k):
    k.box("cream", 0, -0.2, 2.45, 6.5, 0.75, 0.25)
    k.box("red", 0, .3, 2.7, 6.4, .2, 1.45)
    ramp(k, 2.7, 1, front=-.23)
    car(k, -1.45, on(2.7, 1, -1.45), 5.9, 1.0, y=-.14)
