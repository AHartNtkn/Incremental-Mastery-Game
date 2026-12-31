"""Wrapper Kite: folded from the bright paper, leaning by the wall until there is wind."""
import math

LIFE = dict(does="kite", out=True)


def part(k, mat, pts, y):
    cx, cz = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + .12)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        nx, nz = bz - az, ax - bx
        length = math.hypot(nx, nz)
        nx, nz = nx / length, nz / length
        if nx * (cx - ax) + nz * (cz - az) > 0:
            nx, nz = -nx, -nz
        planes.append(((nx, 0, nz), nx * ax + nz * az))
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + .12, max(zs)))


def draw(k):
    x, z, y = 2.6, 1.6, -.2
    top, left, right, foot, middle = (x, z + 1.08), (x - .36, z + .26), (x + .48, z + .26), (x, z - .9), (x, z + .26)
    edge = [(x, z + 1.24), (x - .46, z + .26), (x, z - 1.08), (x + .6, z + .26)]
    part(k, "navy", edge, y + .04)
    for mat, a, b in (("red", top, left), ("yellow", top, right), ("yellow", foot, left), ("red", foot, right)):
        part(k, mat, [a, middle, b], y)
    for dx, dz, mat in ((-.16, -.92, "pink"), (-.42, -1.02, "teal"), (-.68, -.94, "pink")):
        k.box("navy", x + dx + .1, y, z + dz + .1, .14, .08, .1)
        k.box(mat, x + dx, y - .05, z + dz, .3, .1, .15)
