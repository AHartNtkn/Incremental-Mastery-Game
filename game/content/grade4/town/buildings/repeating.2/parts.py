"""What the toadstool nursery's drawings share: the caps, their round spots and where each toadstool stands."""
import math

XS = (-4.02, -1.98, .46, 3.32)
RS = (.92, 1.12, 1.34, 1.54)          # half widths of the caps
ZS = (3.75, 4.35, 5.05, 5.85)        # where each cap's underside is
BASE = 3.1
TALL = .98
CY = 1.3
# die faces, in parts of the cap's half width: (across, up)
FACES = {1: ((0, 0),), 2: ((-.4, -.18), (.4, .2)), 3: ((-.5, -.2), (0, .32), (.5, -.2)),
         4: ((-.4, -.26), (.4, -.26), (-.4, .3), (.4, .3))}


def ellipsoid(cx, cy, cz, a, b, c, n=14, m=6):
    planes = [((0, 0, -1), -cz)]
    for j in range(m):
        e = (j + .5) * (math.pi / 2) / m
        for i in range(n * 2):
            t = i * math.pi / n
            nx, ny, nz = math.cos(e) * math.cos(t) / a, math.cos(e) * math.sin(t) / b, math.sin(e) / c
            l = math.sqrt(nx * nx + ny * ny + nz * nz)
            u = (nx / l, ny / l, nz / l)
            h = math.sqrt((a * u[0]) ** 2 + (b * u[1]) ** 2 + (c * u[2]) ** 2)
            planes.append((u, u[0] * cx + u[1] * cy + u[2] * cz + h))
    planes.append(((0, 0, 1), cz + c))
    return planes


def cap(k, mat, x, r, z, grow=0.0, extra=(), **kw):
    a, b, c = r + grow, r * .9 + grow, r * TALL + grow
    k.poly(mat, ellipsoid(x, CY, z, a, b, c) + list(extra), (x - a, CY - b, z), (x + a, CY + b, z + c), **kw)


def spot(k, x, r, z, dx, du, size=.3, mat="white"):
    """A round spot as we see it, dx right of the cap's middle and du above its underside's middle (in screen units)."""
    u0 = (CY + z) * .7 + du
    planes = []
    for i in range(12):
        t = i * math.pi / 6
        cs, sn = math.cos(t), math.sin(t)
        planes.append(((cs, sn * .7, sn * .7), size + cs * (x + dx) + sn * u0))
    cap(k, mat, x, r, z, .045, planes, no_shadow=True)


def toadstool(k, i, spots):
    """The i-th toadstool, with the given spots of its die face."""
    x, r, z = XS[i], RS[i], ZS[i]
    k.cone("cream", x, CY, BASE, r * .52, r * .38, z - BASE + .1)
    k.cyl("tape", x, CY, z - .18, r * .72, .2)
    cap(k, "red", x, r, z)
    for j in spots:
        a, b = FACES[i + 1][j]
        spot(k, x, r, z, a * r, (.17 + b) * r, .34)
