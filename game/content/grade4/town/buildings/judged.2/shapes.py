"""What the toy box's drawings share: where its parts are, and the shapes the kit has none of."""
import math

W, H = 6.4, 4.2
GOLD = "#fffa20"                      # comes out a clear yellow on a front, where plain yellow goes tan
EDGE = "#ffd600"                      # a deeper gold for its edges, so that their outline stays warm
BALLS = [(-2.16 + i * 1.44, .75, H + .5, .72) for i in range(4)]     # they fit, level with the brim
EXTRA = (1.45, .7, H + 1.95, 1.08)                                    # the one that doesn't
LID = (-3.2, H + .75, 2.9, H + 3.1)
NEAR = .012                           # this much nearer to us along the line of sight, a coat of paint wins and keeps the outline


def lid_height(x):
    x0, z0, x1, z1 = LID
    return z0 + (x - x0) * (z1 - z0) / (x1 - x0)


def gold(k, x, y, z, w, d, h):
    k.box("yellow", x, y, z, w, d, h, colour=EDGE)
    k.box("yellow", x, y - .012, z + .08, w - .2, .012, h - .08, colour=GOLD)


def sphere(k, mat, x, y, z, r, cuts=(), near=NEAR, **kw):
    """A ball of many flat faces, of which only the part inside every plane (normal through the middle, offset) is kept."""
    y, z = y - near, z + near
    planes = []
    for i in range(160):
        e = 1 - 2 * (i + .5) / 160
        q = math.sqrt(1 - e * e)
        n = (q * math.cos(i * 2.39996), q * math.sin(i * 2.39996), e)
        planes.append((n, n[0] * x + n[1] * y + n[2] * z + r))
    for n, offset in cuts:
        planes.append((n, n[0] * x + n[1] * y + n[2] * z + offset))
    k.poly(mat, planes, (x - r, y - r, z - r), (x + r, y + r, z + r), **kw)


def star(k, x, y, z, r):
    """A five-pointed star, flat on a front."""
    for i in range(5):
        a = math.pi / 2 + i * 2 * math.pi / 5
        tip = (x + r * math.cos(a), z + r * math.sin(a))
        left = (x + .48 * r * math.cos(a + .63), z + .48 * r * math.sin(a + .63))
        right = (x + .48 * r * math.cos(a - .63), z + .48 * r * math.sin(a - .63))
        points = [tip, left, (x, z), right]
        planes = [((0, -1, 0), -y), ((0, 1, 0), y + .1)]
        for (ax, az), (bx, bz) in zip(points, points[1:] + points[:1]):
            nx, nz = bz - az, ax - bx
            length = math.hypot(nx, nz)
            planes.append(((nx / length, 0, nz / length), (nx * ax + nz * az) / length))
        k.poly("yellow", planes, (x - r, y, z - r), (x + r, y + .1, z + r), no_shadow=True, colour=GOLD)


def lid(k, mat, near=0.0):
    x0, z0, x1, z1 = LID
    k.leaning(mat, x0, z0 + near, x1, z1 + near, 1.2 - near, 1.3, 1.4)


def sill(k, x):
    gold(k, x, -.24, .68, 1.44, .24, .2)
