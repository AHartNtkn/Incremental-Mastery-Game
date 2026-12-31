"""Is the fold a line of symmetry: a butterfly house, painted on one half and folded, so that every dab on one wing has its match
on the other across the crease."""
import math

LEAN = math.radians(29)   # the wings lie back from upright, so their faces look up at us
S, C = math.sin(LEAN), math.cos(LEAN)
FOOT_Y, FOOT_Z = .35, .35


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


def cut(k, mat, points, back, front):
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
    k.poly(mat, planes, tuple(map(min, zip(*corners))), tuple(map(max, zip(*corners))))


def oval(x, v, a, b, turn=0.0, n=24):
    c, s = math.cos(turn), math.sin(turn)
    return [(x + a * math.cos(t) * c - b * math.sin(t) * s, v + a * math.cos(t) * s + b * math.sin(t) * c)
            for t in (2 * math.pi * i / n for i in range(n))]


def wings(k, side):
    m = lambda points: [(side * x * .965, v) for x, v in points]
    upper = oval(2.55, 5.25, 2.35, 1.75, .5) + [(.3, 3.4), (.3, 5.0)]
    lower = oval(2.2, 2.0, 1.95, 1.55, -.45) + [(.3, 3.4), (.3, 1.6)]
    # each wing: a dark rim of paint, then its colour inside it
    for mat, shape, t in (("purple", lower, 0), ("purple", upper, .04)):
        cut(k, mat, m(shape), -.45, t)
    cut(k, "teal", m(oval(2.2, 2.0, 1.55, 1.18, -.45) + [(.5, 3.0), (.5, 1.8)]), 0, .1)
    cut(k, "orange", m(oval(2.55, 5.25, 1.95, 1.38, .5) + [(.5, 3.6), (.5, 4.8)]), 0, .14)
    # the dabs, the same on both halves
    cut(k, "white", m(oval(3.05, 5.65, .85, .85)), 0, .2)
    cut(k, "purple", m(oval(3.05, 5.65, .48, .48)), 0, .26)
    cut(k, "yellow", m(oval(1.8, 4.4, .5, .5)), 0, .2)
    # the lower dabs are round windows
    cut(k, "cream", m(oval(2.55, 1.85, .92, .92)), 0, .2)
    cut(k, "window", m(oval(2.55, 1.85, .66, .66)), 0, .28)
    for x, v in ((4.0, 4.75), (1.75, 6.15), (3.45, .95)):
        cut(k, "white", m(oval(x, v, .25, .25, n=12)), 0, .2)
    for x, v, r in ((1.2, 5.6, .2), (3.9, 6.25, .17)):
        cut(k, "yellow", m(oval(x, v, r, r, n=12)), 0, .2)


def draw(k):
    for side in (-1, 1):
        wings(k, side)
    # its body, which is the house, standing on the crease
    k.cyl("cream", 0, 1.0, 0, 1.45, .22)
    k.cyl("yellow", 0, 1.0, 0, 1.3, 2.5)
    k.cyl("purple", 0, 1.0, 2.5, 1.36, .34)
    k.ball("yellow", 0, 1.0, 3.1, 1.12)
    k.door(y=-.3, mat="door")

    # its head, looking at us
    k.ball("yellow", 0, .7, 4.95, 1.25)
    for side in (-1, 1):
        k.ball("white", side * .5, -.4, 5.2, .4)
        k.ball("black", side * .46, -.7, 5.4, .2)
        k.ball("white", side * .46 - .08, -.86, 5.62, .08)
        k.ball("pink", side * .82, -.3, 4.62, .2)
    for i in range(-4, 5):   # a smile
        k.ball("black", i * .09, -.6, 4.45 + .016 * i * i, .08)
    for side in (-1, 1):
        for i in range(22):
            t = i / 21
            k.ball("purple", side * (.45 + 1.0 * t * t), .55, 5.9 + 2.3 * t - .5 * t * t, .13)
        k.ball("pink", side * 1.5, .5, 7.8, .45)
        k.ball("white", side * 1.5 - .14, .1, 7.95, .13)


    # the crease it was folded on, the line of symmetry, dashed as it is drawn in class: down the middle of its head
    for first in (28, 62, 98):
        for i in range(8):
            a = math.radians(first + 2.4 * i)
            k.ball("purple", 0, .7 - 1.24 * math.cos(a), 4.95 + 1.24 * math.sin(a), .1)
