"""The parts of the strawberry-milk dairy that the first day and its upgrades share."""
import math

XS = (.4, 1.7, 3.0, 4.3)        # where the four glasses stand
FULL = (1, .6, 0, 0)            # ready, filling, waiting, waiting
GLASS_Y, TALL = -.75, 2.45
ROOF = 3.2
FIRST, SECOND, BACK = -3.45, -1.35, 1.3     # the two upright cartons
TIP_X, TIP_Z, TIP_DEG = 3.2, 5.6, 118       # the third, turned right over


def prism(k, mat, pts, y0, y1, **kw):
    """A convex shape drawn from the front (x, z points), y0 to y1 deep."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    pts = pts if area > 0 else pts[::-1]
    planes = [((0, -1, 0), -y0), ((0, 1, 0), y1)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        dx, dz = bx - ax, bz - az
        L = math.hypot(dx, dz)
        n = (dz / L, 0, -dx / L)
        planes.append((n, n[0] * ax + n[2] * az))
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), y0, min(zs)), (max(xs), y1, max(zs)), **kw)


def berry(k, x, y, z, s=1.0):
    """A strawberry, its face at y."""
    prism(k, "red", [(x + a * s, z + b * s) for a, b in ((-.22, -.65), (.22, -.65), (.62, -.05), (.62, .28), (.36, .48), (-.36, .48), (-.62, .28), (-.62, -.05))], y - .06, y)
    for a in (-.3, .1, .4):
        k.box("green", x + (a - .05) * s, y - .1, z + .4 * s, .2 * s, .04, .26 * s)
    k.box("green", x, y - .1, z + .65 * s, .14, .04, .25 * s)
    for a, b in ((-.3, .05), (.25, .1), (-.05, -.28)):
        k.box("yellow", x + a * s, y - .09, z + b * s, .12, .03, .14)


def carton(k, x, y=BACK, z=ROOF):
    w, h = 2.0, 3.0
    k.box("blue", x, y, z, w, 1.6, h)
    prism(k, "white", [(x - w / 2, z + h), (x + w / 2, z + h), (x, z + h + 1.15)], y, y + 1.6)
    k.box("white", x, y + .1, z + h + .95, .5, 1.4, .55)


def label(k, x, y=BACK, z=ROOF):
    k.disc("white", x, y - .1, z + 1.5, .9, .1)
    berry(k, x, y - .12, z + 1.5)


def turn():
    a = math.radians(TIP_DEG)
    ux, uz = -math.sin(a), math.cos(a)        # from its foot toward its top
    vx, vz = uz, -ux
    return lambda s, t: (TIP_X + .92 * (ux * s + vx * t), TIP_Z + .92 * (uz * s + vz * t))


def tipped(k):
    at = turn()
    shape = lambda mat, st, y0, y1: prism(k, mat, [at(*p) for p in st], y0, y1)
    shape("blue", [(-1.55, -1.05), (.95, -1.05), (.95, 1.05), (-1.55, 1.05)], -.7, .5)
    shape("white", [(.95, -1.05), (1.95, 0), (.95, 1.05)], -.7, .5)
    shape("white", [(1.75, -.27), (2.25, -.27), (2.25, .27), (1.75, .27)], -.6, .4)


def tipped_label(k):
    mx, mz = turn()(-.3, 0)
    k.disc("white", mx, -.82, mz, .84, .12)
    berry(k, mx, -.84, mz)


def glass(k, x, full):
    """A tall tumbler, wider at its mouth."""
    y, H = GLASS_Y, TALL
    level = max(.24, H * full)
    r = lambda q: .4 + .22 * q / H
    k.cyl("white", x, y, 0, r(0), .24)
    if full:
        k.cone("pink", x, y, .24, r(.24), r(level), level - .24)
    if full < 1:
        k.cone("glass", x, y, level, r(level), r(H), H - level)
    k.cyl("glass", x, y, H, .65, .14)
    k.cyl("pink" if full else "blue", x, y, H + .14, .48, .02)


def pour(k):
    lip = turn()(1.85, -.3)
    milk = "#ffc4c8"
    k.leaning("pink", XS[1], 2.3, XS[1], lip[1] - .2, -.9, .55, .15, no_shadow=True, colour=milk)
    k.leaning("pink", XS[1], lip[1] - .3, lip[0], lip[1] + .1, -.75, .5, .2, no_shadow=True, colour=milk)
