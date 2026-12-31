"""A whirly pinwheel standing up behind the lid."""
import math
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x, y, z = 0, 2.66, 8.5
    k.box("metal", x, y, 5.0, .16, .1, z - 5.0)
    for (dx, dz), mat in zip(((0, 1), (1, 0), (0, -1), (-1, 0)), ("teal", "yellow", "teal", "yellow")):
        # each sail a triangle from the middle
        a, b, c = (x, z), (x + .95 * dx, z + .95 * dz), (x + .74 * dx - .74 * dz, z + .74 * dz + .74 * dx)
        planes = [((0, -1, 0), -(y - .1)), ((0, 1, 0), y)]
        for p, q, other in ((a, b, c), (b, c, a), (c, a, b)):
            nx, nz = q[1] - p[1], p[0] - q[0]
            if nx * (other[0] - p[0]) + nz * (other[1] - p[1]) > 0:
                nx, nz = -nx, -nz
            length = math.hypot(nx, nz)
            planes.append(((nx / length, 0, nz / length), (nx * p[0] + nz * p[1]) / length))
        xs, zs = [a[0], b[0], c[0]], [a[1], b[1], c[1]]
        k.poly(mat, planes, (min(xs), y - .1, min(zs)), (max(xs), y, max(zs)), **({"colour": s["GOLD"]} if mat == "yellow" else {}))
    k.ball("red", x, y - .18, z, .24)
