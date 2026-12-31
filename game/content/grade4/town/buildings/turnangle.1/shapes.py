"""What the circle painter's pieces share: flat shapes seen from the front, and rings that look round."""
import math

TALL = 2 ** .5          # a unit of height is shorter on screen than one of width: this makes a circle look round
CZ = 6.15               # the canvas's middle
CANVAS = "#ffffff"      # the palest white, for the canvas
R = 2.75                # the canvas's edge, and the outer edge of its wooden hoop


FWD = .566              # the house stands this far forward: nearer to us is lower on the picture, clear of the door behind


def at(r, a):
    """The point r from the middle, a degrees clockwise from the top."""
    a = math.radians(a)
    return r * math.sin(a), CZ + r * math.cos(a) * TALL


def prism(k, mat, pts, y, d=.14, **kw):
    """A flat shape seen from the front: its corners (x, z) in order, its face at y."""
    cx = sum(p[0] for p in pts) / len(pts)
    cz = sum(p[1] for p in pts) / len(pts)
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:] + pts[:1]):
        nx, nz = z1 - z0, x0 - x1
        L = math.hypot(nx, nz)
        if L < 1e-6:
            continue
        nx, nz = nx / L, nz / L
        if nx * (cx - x0) + nz * (cz - z0) > 0:
            nx, nz = -nx, -nz
        planes.append(((nx, 0, nz), nx * x0 + nz * z0))
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + d, max(zs)), **kw)


def ring(k, mat, r0, r1, a0, a1, y, **kw):
    n = max(1, round((a1 - a0) / 6))
    for i in range(n):
        a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        prism(k, mat, [at(r0, a), at(r1, a), at(r1, b), at(r0, b)], y, **kw)


def disc(k, mat, r, y, **kw):
    prism(k, mat, [at(r, a) for a in range(0, 360, 6)], y, **kw)


def tin(k, s):
    """An open tin of red paint, brimming over, at the house's left (s = -1) or right."""
    x = s * 4.25
    k.cyl("metal", x, .2, 0, 1.05, 2.75)
    k.cyl("red", x, .2, .4, 1.08, .95, no_shadow=True)
    k.cyl("white", x, .2, 2.75, 1.13, .2)
    k.cyl("red", x, .2, 2.85, .88, .14)
    for dx, long in ((-.45, .75), (.1, 1.3), (.6, .55)):
        z = 2.95 - long
        k.box("red", x + dx, -.97, z, .34, .24, long, no_shadow=True)
        k.disc("red", x + dx, -.97, z, .17, .24, no_shadow=True)
