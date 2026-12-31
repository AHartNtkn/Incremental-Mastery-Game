"""The fan theatre's shared shapes: the fan, the set square in its corner, and the walls below."""
import math

PX, PZ = -.29, 3.15          # the fan's pivot
R, OPEN, PLEATS = 4.07, 150, 10
UP = 1.25                    # heights are stretched a little, as up is seen shorter than across
INNER, RIM = 1.5, R - .55    # where the paper starts, and where its edge starts
HALF = 1.9                   # half the width of the first day's house
END = 3.65                   # where a wing ends
STEP = OPEN / PLEATS


def prism(k, mat, pts, y0, **kw):
    """pts: (across, up) from the pivot, convex, anticlockwise."""
    # the camera sees height and depth alike, so lifting what is nearer by as much keeps every layer exactly on the paper
    p = [(PX + a, PZ + .6 + b * UP - y0) for a, b in pts]
    p = [q for i, q in enumerate(p) if math.dist(q, p[i - 1]) > 1e-6]
    y1 = y0 + .02
    planes = [((0, -1, 0), -y0), ((0, 1, 0), y1)]
    for (x0, z0), (x1, z1) in zip(p, p[1:] + p[:1]):
        n = (z1 - z0, 0, x0 - x1)
        size = math.hypot(n[0], n[2])
        n = (n[0] / size, 0, n[2] / size)
        planes.append((n, n[0] * x0 + n[2] * z0))
    k.poly(mat, planes, (min(x for x, z in p), y0, min(z for x, z in p)), (max(x for x, z in p), y1, max(z for x, z in p)), **kw)


def at(r, t):
    return (r * math.cos(math.radians(t)), r * math.sin(math.radians(t)))


def pleat(k, i, mat, r0, r1, y, colour=None, scallop=False):
    a, b = i * STEP, (i + 1) * STEP
    outer = [at(r1, a)] + ([at(r1 + .24, (a + b) / 2)] if scallop else []) + [at(r1, b)]
    prism(k, mat, [at(r0, a)] + outer + [at(r0, b)], y, **({"colour": colour} if colour else {}))


def stick(k, mat, t, r0, r1, w, y, **kw):
    sx, sz = -math.sin(math.radians(t)) * w, math.cos(math.radians(t)) * w
    a, b = at(r0, t), at(r1, t)
    prism(k, mat, [(a[0] - sx, a[1] - sz), (b[0] - sx, b[1] - sz), (b[0] + sx, b[1] + sz), (a[0] + sx, a[1] + sz)], y, **kw)


def set_square(k, mat, y, mark, colour=None):
    """Its square corner at the pivot, marked with the little square."""
    L, W = 3.45, .8
    q = W * (1 + math.sqrt(2))
    outer = [(0, 0), (L, 0), (0, L)]
    inner = [(W, W), (L - q, W), (W, L - q)]
    for i in range(3):
        j = (i + 1) % 3
        prism(k, mat, [outer[i], outer[j], inner[j], inner[i]], y, **({"colour": colour} if colour else {}))
    s, t = .78, .15
    prism(k, mark, [(s - t, 0), (s, 0), (s, s), (s - t, s)], y - .02)
    prism(k, mark, [(0, s - t), (s - t, s - t), (s - t, s), (0, s)], y - .02)
    for d in (1.6, 2.2):     # a ruler's marks up both legs
        prism(k, mark, [(d, 0), (d + .14, 0), (d + .14, .42), (d, .42)], y - .02)
        prism(k, mark, [(0, d), (.42, d), (.42, d + .14), (0, d + .14)], y - .02)


def walls(k, x0, x1):
    mid, w = (x0 + x1) / 2, x1 - x0
    k.box("teal", mid, 0, 0, w, .6, 2.9)
    k.box("cream", mid, -.1, 2.9, w, .7, .3)


def post(k, x):
    k.box("cream", x, -.06, 0, .26, .1, 2.9)


def curtains(k, x, w, z=.7, h=1.1):
    k.window(x, 0, z, w, h)
    for side in (-1, 1):
        k.box("red", x + side * (w / 2 - .09), -.16, z, .18, .06, h)
    k.box("red", x, -.17, z + h - .26, w, .06, .26)
