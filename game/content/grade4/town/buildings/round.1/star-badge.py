"""A great gold star over the round window, high in the middle of the hill."""
import math

Z, OUT, IN = 3.45, .76, .36


def star(k, mat, y, grow, **kw):
    ring = [((OUT if i % 2 == 0 else IN) + grow) for i in range(10)]
    pts = [(r * math.cos(math.pi / 2 + i * math.pi / 5), Z + r * math.sin(math.pi / 2 + i * math.pi / 5)) for i, r in enumerate(ring)]
    for i in range(10):
        corners = [(0, Z), pts[i], pts[(i + 1) % 10]]
        planes = [((0, -1, 0), -y), ((0, 1, 0), y + .03)]
        for j in range(3):
            (ax, az), (bx, bz) = corners[j], corners[(j + 1) % 3]
            length = math.hypot(bx - ax, bz - az)
            n = ((bz - az) / length, 0, (ax - bx) / length)
            planes.append((n, n[0] * ax + n[2] * az + .004))
        xs, zs = [c[0] for c in corners], [c[1] for c in corners]
        k.poly(mat, planes, (min(xs) - .01, y, min(zs) - .01), (max(xs) + .01, y + .03, max(zs) + .01), no_shadow=True, **kw)


def draw(k):
    star(k, "darkwood", -.15, .09)
    star(k, "yellow", -.18, 0, colour="#ffd414")
