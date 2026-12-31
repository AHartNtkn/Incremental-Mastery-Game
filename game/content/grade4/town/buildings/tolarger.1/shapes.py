"""The bucket house's measures, shared by its pieces so that they fit like a jigsaw."""
import math

LOW_W, TOP_W, HIGH = 2.6, 3.6, 4.8      # the great bucket: across at its foot, at its top, and how tall
SIDE = 2.95                             # where the little buckets stand, left and right
SHELF, TOPSHELF = 1.0, 4.8
PL, PT, PH = 1.05, 1.46, 1.35           # a little bucket: across at its foot and top, and how tall

# the sandcastle porch's place over the door, which the paint leaves alone: across, and from and to what height
PORCH = (1.18, 1.62, 2.72)
BAND = (3.9, 4.45)
HOOP = 4.45


def half(z):
    return LOW_W / 2 + (TOP_W - LOW_W) / 2 * z / HIGH


def slab(k, mat, y, d, z0, z1, x0=-9, x1=9):
    """A sheet on the great bucket's front, between these heights, cut to its sloping sides and to x0..x1."""
    a = (TOP_W - LOW_W) / 2
    n = math.hypot(HIGH, a)
    b = half(z1)
    k.poly(mat, [((HIGH / n, 0, -a / n), HIGH * LOW_W / 2 / n), ((-HIGH / n, 0, -a / n), HIGH * LOW_W / 2 / n),
                 ((-1, 0, 0), -x0), ((1, 0, 0), x1), ((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), -z0), ((0, 0, 1), z1)],
           (max(x0, -b), y, z0), (min(x1, b), y + d, z1))


def pail(k, mat, x, y, z, low, top, h, d, **kw):
    a = (top - low) / 2
    n = math.hypot(h, a)
    k.poly(mat, [((h / n, 0, -a / n), (h * (x + low / 2) - a * z) / n), ((-h / n, 0, -a / n), (-h * (x - low / 2) - a * z) / n),
                 ((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), -z), ((0, 0, 1), z + h)],
           (x - top / 2, y, z), (x + top / 2, y + d, z + h), **kw)


def handle(k, mat, x, y, z, r, rise, wire, t0=0.0, t1=1.0):
    for i in range(int(t0 * 60), int(t1 * 60) + 1):
        t = math.pi * i / 60
        k.ball(mat, x + r * math.cos(t), y, z + rise * math.sin(t), wire, no_shadow=True)


def little(k, x, z, body="metal", inside="black"):
    """A little bucket standing, its foot at (x, z): the great one's small twin."""
    pail(k, body, x, .25, z, PL, PT, PH, .75)
    k.box("cream", x, .17, z + PH, PT + .16, .91, .16)
    k.box(inside, x, .29, z + PH + .12, PT - .1, .55, .06)
    handle(k, "metal", x, .62, z + PH + .16, PT / 2, .7, .07)


def stand(k, side):
    """A shelf on a spade handle, over a little bucket."""
    x = side * SIDE
    k.box("wood", x, 1.0, SHELF + .22, .22, .2, TOPSHELF - SHELF - .22)
    for way in (-1, 1):
        k.leaning("wood", x, TOPSHELF - .95, x + way * .72, TOPSHELF - .02, .7, .2, .15)
    k.box("lightwood", x, .15, TOPSHELF, 1.82, 1.05, .22)
