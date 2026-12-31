"""A great leaf held up behind him for shade."""
import math


def blade(k, mat, x, z, length, width, angle, y, d, **kw):
    """A pointed leaf facing us, from its stalk end at (x, z), rising by `angle`."""
    ux, uz = math.cos(angle), math.sin(angle)
    cx, cz = x + ux * length / 2, z + uz * length / 2
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for side in (-1, 1):
        for t in (-.85, -.55, -.2, .2, .55, .85):
            along, across = t * length / 2, side * width / 2 * (1 - t * t)
            na, nc = width * t, side * length / 2
            L = math.hypot(na, nc)
            n = ((na * ux - nc * uz) / L, 0, (na * uz + nc * ux) / L)
            px, pz = cx + ux * along - uz * across, cz + uz * along + ux * across
            planes.append((n, n[0] * px + n[2] * pz))
    k.poly(mat, planes, (cx - length / 2, y, cz - length / 2), (cx + length / 2, y + d, cz + length / 2), **kw)


def draw(k):
    k.leaning("leaf", -1.9, 2.6, -.9, 4.4, 1.0, .24, .2)
    blade(k, "lightleaf", -1.05, 4.2, 2.3, 1.9, .3, .9, .1)
    k.leaning("leaf", -.9, 4.25, .75, 4.75, .8, .18, .08, no_shadow=True)
