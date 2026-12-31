"""Add mixed numbers: a pie house, a bare tin under a plain pie, three quarters home and the last quarter coming in."""
import math

H = 2.6     # the tin's rim


def wedge(k, mat, cx, cy, z, r, h, a0, a1, gap=0.0, n=6, slab=None):
    a0, a1 = math.radians(a0), math.radians(a1)
    step = (a1 - a0) / n
    planes = [((math.cos(a), math.sin(a), 0), math.cos(a) * cx + math.sin(a) * cy + r * math.cos(step / 2))
              for a in (a0 + (i + .5) * step for i in range(n))]
    for nx, ny in ((math.sin(a0), -math.cos(a0)), (-math.sin(a1), math.cos(a1))):
        planes.append(((nx, ny, 0), nx * cx + ny * cy - gap))
    if slab:   # keep only what lies within w/2 of the line at `off` along the given axis
        axis, off, w = slab
        n3 = (1, 0, 0) if axis == 0 else (0, 1, 0)
        at = (cx, cy)[axis] + off
        planes += [(n3, at + w / 2), (tuple(-v for v in n3), w / 2 - at)]
    planes += [((0, 0, -1), -z), ((0, 0, 1), z + h)]
    k.poly(mat, planes, (cx - r, cy - r, z), (cx + r, cy + r, z + h))


# Where the big pie's quarters lie: (middle x, middle y, underside, quarter). The last is the one coming in.
BIG, THICK = 2.45, .65
QUARTERS = [(0, 2.7, 4.9, q) for q in (0, 1, 2)] + [(.8, 1.95, 6.45, 3)]


def draw(k):
    k.cone("metal", 0, 2.4, 0, 2.4, 2.6, H)
    k.cyl("white", 0, 2.4, H, 2.55, .2)
    k.door(0, -.05, w=1.3, h=1.75, mat="red")
    # the stand, the plate and the pie
    k.cyl("metal", 0, 2.7, H + .2, .9, 1.9)
    k.cyl("white", 0, 2.7, 4.7, BIG + .2, .2)
    k.box("metal", 1.9, .8, 6.31, 1.3, 1.0, .14)
    k.turned("red", 3.1, 1.15, 6.25, 1.2, .4, .24, .2)
    for cx, cy, z, q in QUARTERS:
        wedge(k, "bread", cx, cy, z, BIG, THICK, 90 * q, 90 * q + 90, .05)
        wedge(k, "cheese", cx, cy, z + THICK, BIG - .3, .04, 90 * q, 90 * q + 90, .1)
        mid = math.radians(90 * q + 45)     # a slit to let the steam out
        x, y = cx + 1.35 * math.cos(mid), cy + 1.35 * math.sin(mid)
        k.turned("crust", x, y, z + THICK, .9, .22, .06, mid)
