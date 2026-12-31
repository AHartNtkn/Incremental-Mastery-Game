"""Is the fold a line of symmetry: a butterfly house, painted on one half and folded, so that every dab on one wing has its match
on the other across the crease."""
import math

LEAN = math.radians(29)   # the wings lie back from upright, so their faces look up at us
S, C = math.sin(LEAN), math.cos(LEAN)
FOOT_Y, FOOT_Z = .35, .35
SIZE = .72


def hull(points):
    pts = sorted(set(points))
    cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and cross(out[-2], out[-1], p) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])   # anticlockwise


def cut(k, mat, points, back, front, **kw):
    """A shape cut out flat in the wings' plane: points are (across, up the wing), from `back` to `front` out of the plane."""
    pts = hull(points)
    n = (0, -C, S)
    at = lambda x, v, t: (x, FOOT_Y + v * S - t * C, FOOT_Z + v * C + t * S)
    base = n[1] * FOOT_Y + n[2] * FOOT_Z
    planes = [(n, base + front), (tuple(-a for a in n), -base - back)]
    for (x0, v0), (x1, v1) in zip(pts, pts[1:] + pts[:1]):
        length = math.hypot(x1 - x0, v1 - v0)
        ex, ev = (v1 - v0) / length, -(x1 - x0) / length
        normal = (ex, ev * S, ev * C)
        p = at(x0, v0, 0)
        planes.append((normal, sum(a * b for a, b in zip(normal, p))))
    corners = [at(x, v, t) for x, v in pts for t in (back, front)]
    k.poly(mat, planes, tuple(map(min, zip(*corners))), tuple(map(max, zip(*corners))), **kw)


def oval(x, v, a, b, turn=0.0, n=24):
    c, s = math.cos(turn), math.sin(turn)
    return [(x + a * math.cos(t) * c - b * math.sin(t) * s, v + a * math.cos(t) * s + b * math.sin(t) * c)
            for t in (2 * math.pi * i / n for i in range(n))]


def wings(k, side):
    m = lambda points: [(side * x * SIZE * .965, v * SIZE) for x, v in points]
    upper = oval(2.55, 5.25, 2.35, 1.75, .5) + [(.3, 3.4), (.3, 5.0)]
    lower = oval(2.2, 2.0, 1.95, 1.55, -.45) + [(.3, 3.4), (.3, 1.6)]
    for shape, t in ((lower, 0), (upper, .04)):   # a dark rim of paint, then its colour inside it
        cut(k, "purple", m(shape), -.35, t)
    cut(k, "teal", m(oval(2.2, 2.0, 1.55, 1.18, -.45) + [(.5, 3.0), (.5, 1.8)]), 0, .1)
    cut(k, "orange", m(oval(2.55, 5.25, 1.9, 1.33, .5) + [(.5, 3.6), (.5, 4.8)]), 0, .14)
    # the dabs, the same on both halves
    cut(k, "white", m(oval(3.0, 5.6, .9, .9)), 0, .2)
    cut(k, "purple", m(oval(3.0, 5.6, .48, .48)), 0, .26)
    cut(k, "yellow", m(oval(1.9, 4.3, .48, .48, n=12)), 0, .2)
    # the lower dabs are round windows
    cut(k, "cream", m(oval(2.5, 2.0, .95, .95)), 0, .2)
    cut(k, "window", m(oval(2.5, 2.0, .64, .64)), 0, .28)
    for x, v in ((3.9, 4.5), (1.7, 6.0), (3.6, 1.05)):
        cut(k, "white", m(oval(x, v, .26, .26, n=12)), 0, .2)


def draw(k):
    for side in (-1, 1):
        wings(k, side)
    # the two halves are one sheet, and the crease down it is the line of symmetry, dashed as it is drawn in class
    cut(k, "purple", [(-.25, 1.0), (.25, 1.0), (-.25, 4.9), (.25, 4.9)], -.3, .08)
    for i in range(3):
        v = 3.9 + .34 * i
        cut(k, "white", [(-.11, v), (.11, v), (-.11, v + .2), (.11, v + .2)], 0, .14)

    # its body, which is the house, standing on the crease
    k.cyl("cream", 0, .9, 0, 1.3, .2)
    k.cyl("yellow", 0, .9, 0, 1.15, 2.4)
    k.door(y=-.3)

    # its head, looking at us, held up and forward so that the whole face shows
    y, z = .3, 3.8
    k.ball("yellow", 0, y, z, 1.15)
    # the face, drawn a pixel at a time so that it reads from the street: two bright eyes, rosy cheeks, a smile
    def dot(mat, col, row, wide=1, tall=1, layer=0):
        """`wide` by `tall` pixels, col pixels right of the crease and row pixels down from the eyes' top."""
        k.box(mat, (col + wide / 2) * .1, -1.3 - .06 * layer, 5.7 - (row + tall) * .142, wide * .1, .06, tall * .142, no_shadow=True)

    for left in (-6, 3):
        dot("white", left, 0, 3, 4)
        dot("black", left + (1 if left < 0 else 0), 1, 2, 3, layer=1)
        dot("white", left + (1 if left < 0 else 0), 1, layer=2)
    for col in (-8, 6):
        dot("pink", col, 4, 2, layer=1)
    for col, row in ((-3, 5), (-2, 6), (-1, 6), (0, 6), (1, 6), (2, 5)):
        dot("black", col, row, layer=1)
    # dashes of the crease over its forehead
    for deg in (66, 90):
        a = math.radians(deg)
        for d in (-5, 0, 5):
            b = a + math.radians(d)
            k.ball("purple", 0, y - 1.14 * math.cos(b), z + 1.14 * math.sin(b), .09, no_shadow=True)
    for side in (-1, 1):
        for i in range(20):
            t = i / 19
            k.ball("purple", side * (.45 + .85 * t * t), .55, 4.5 + 2.0 * t - .45 * t * t, .12, no_shadow=True)
        k.ball("pink", side * 1.34, .5, 6.2, .36, no_shadow=True)
        k.ball("white", side * 1.34 - .1, .18, 6.34, .11, no_shadow=True)
