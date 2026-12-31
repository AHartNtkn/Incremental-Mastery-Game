"""Round up: a toy-block parking garage, one floor and an open frame, where cars only ever drive up. The counter on top has clicked up to 400."""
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
    k.box("lightwood", 0, 0, 0, 6.4, 2.4, 2.2)
    k.box("cream", 0, -.2, 2.2, 6.6, 2.7, .25)
    k.door(0, 0)
    for x in (-2.15, 2.15):
        k.window(x, 0, .55, 1.3, 1.0)
    k.box("lightwood", 0, .45, 2.45, 6.4, .3, 4.1)
    k.box("cream", 0, .4, 6.55, 6.55, .45, .25)
    ramp(k, 2.7, 1, rail=False)
    car(k, -1.45, on(2.7, 1, -1.45), 5.9, 1.0)
    k.box("cream", 0, -.2, 2.45, 6.5, .75, .25)
    k.box("darkwood", 0, .25, 6.8, 3.3, .8, 2.0)
    for i, x in enumerate((-1.05, 0, 1.05)):
        k.box("white", x, .17, 7.0, .92, .1, 1.6, text="400"[i], ink="red" if i == 0 else "black", letter=2)
