"""What the butterfly house and its upgrades share: the wings' plane, their outlines, and painting round the places where
another step will go, so that the steps fit like pieces of a jigsaw. Everything on one side is mirrored to the other."""
import math

LEAN = math.radians(29)        # the wings lie back from upright, so their faces look up at us
S, C = math.sin(LEAN), math.cos(LEAN)
FOOT_Y, FOOT_Z = .35, .2
ROOT, GROWN = (.3, 3.4), .82   # the first day's wings are the grown ones drawn this much smaller about the root
FRONT = .12                    # everything painted on a wing lies in this one plane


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
    return half(pts) + half(pts[::-1])


def oval(x, v, a, b, turn=0.0, n=28):
    c, s = math.cos(turn), math.sin(turn)
    return [(x + a * math.cos(t) * c - b * math.sin(t) * s, v + a * math.cos(t) * s + b * math.sin(t) * c)
            for t in (2 * math.pi * i / n for i in range(n))]


def clip(points, lo=-99, hi=99):
    """The part of a convex shape between v=lo and v=hi."""
    pts = hull(points)
    for bound, keep in ((lo, 1), (hi, -1)):
        out = []
        for (x0, v0), (x1, v1) in zip(pts, pts[1:] + pts[:1]):
            a, b = keep * (v0 - bound), keep * (v1 - bound)
            if a >= 0:
                out.append((x0, v0))
            if a * b < 0:
                out.append((x0 + (x1 - x0) * a / (a - b), bound))
        pts = out
    return pts


def cut(k, mat, points, back, front, side=1, **kw):
    """A shape cut out flat in the wings' plane: points are (across, up the wing), from `back` to `front` out of the plane."""
    pts = hull([(side * x, v) for x, v in points])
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


small = lambda pts: [(ROOT[0] + GROWN * (x - ROOT[0]), ROOT[1] + GROWN * (v - ROOT[1])) for x, v in pts]
# The colour of each wing as it is on the first day (unpainted), and the edges round it.
UPPER = hull(small(oval(3.15, 5.35, 2.0, 1.33, .45) + [(.5, 3.4), (.5, 4.9)]))
LOWER = hull(small(oval(2.7, 2.05, 1.65, 1.17, -.4) + [(.5, 3.4), (.5, 1.3)]))
UPPER_EDGE = hull(small(oval(3.15, 5.35, 2.3, 1.61, .45) + [(.25, 3.15), (.25, 5.15)]))
LOWER_EDGE = hull(small(oval(2.7, 2.05, 1.95, 1.45, -.4) + [(.25, 3.55), (.25, .95)]))
# Where later steps go, which the paint leaves bare.
EYE = (3.0, 5.15, .8)
DOTS = ((1.85, 4.7, .34), (2.42, 4.0, .3), (3.2, 2.45, .28), (3.0, 1.62, .28))
EYESPOT = oval(EYE[0], EYE[1], EYE[2], EYE[2], n=24)
ROUND = (2.22, 2.42, .68)
WINDOW = oval(ROUND[0], ROUND[1], ROUND[2], ROUND[2], n=24)
DOT_SHAPES = [oval(x, v, r, r, n=20) for x, v, r in DOTS]
HOLES = [EYESPOT, WINDOW, *DOT_SHAPES]
RING = .13   # the purple outline the paint leaves round each bare place, so that it reads as a white marking
RINGS = [oval(x, v, r + RING, r + RING, n=24) for x, v, r in (EYE, ROUND, *DOTS)]
STEP = .025   # the height of the strips; the paint and what fills its holes share them, so they meet without a gap


def span(pts, v):
    """Where a convex shape lies across, at height v."""
    xs = [x0 + (x1 - x0) * (v - v0) / (v1 - v0) for (x0, v0), (x1, v1) in zip(pts, pts[1:] + pts[:1]) if (v0 - v) * (v1 - v) <= 0 and v0 != v1]
    return (min(xs), max(xs)) if xs else None


def strips(k, mat, lo, hi, across):
    """Both wings' strips between v=lo and v=hi; across(v) lists the stretches to paint at that height."""
    for i in range(round(lo / STEP), round(hi / STEP)):
        for a, b in across((i + .5) * STEP):
            for side in (-1, 1):
                cut(k, mat, [(a, i * STEP), (b, i * STEP), (b, (i + 1) * STEP), (a, (i + 1) * STEP)], FRONT - .005, FRONT, side)


def less(parts, hole, v):
    """The stretches, without what the hole takes of them at height v."""
    h = span(hole, v)
    return [p for a, b in parts for p in ((a, min(b, h[0])), (max(a, h[1]), b)) if p[1] - p[0] > .005] if h else parts


def paint(k, mat, shape, lo, hi):
    """Paints both wings' shape between v=lo and v=hi, round every hole, and outlines each in purple."""
    def whole(v):
        w = span(shape, v)
        return [(w[0] - .04, w[1] + .04)] if w else []

    def colour(v):
        parts = whole(v)
        for ring in RINGS:
            parts = less(parts, ring, v)
        return parts

    def outline(v):
        parts = []
        for a, b in whole(v):
            for ring in RINGS:
                r = span(ring, v)
                if r and min(b, r[1]) > max(a, r[0]):
                    parts.append((max(a, r[0]), min(b, r[1])))
        for hole in HOLES:
            parts = less(parts, hole, v)
        return parts
    strips(k, mat, lo, hi, colour)
    strips(k, "purple", lo, hi, outline)


def fill(k, mat, hole):
    """Fills one hole, on both wings."""
    strips(k, mat, 0, 8, lambda v: [span(hole, v)] if span(hole, v) else [])


# The dance floor: a deck in the middle, and a big round spot at each end of it where a dancer stands.
DECK = (2.4, -.96, .34)            # half its width, its near and far edges
SPOT = (3.35, -.31, .95, .64)      # a dancer's place: across, away, and the two half widths


def flat(k, mat, pts, z, h, **kw):
    """A flat shape lying on the ground."""
    pts = hull(pts)
    planes = [((0, 0, 1), z + h), ((0, 0, -1), -z)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        l = math.hypot(x1 - x0, y1 - y0)
        n = ((y1 - y0) / l, -(x1 - x0) / l, 0)
        planes.append((n, n[0] * x0 + n[1] * y0))
    xs, ys = zip(*pts)
    k.poly(mat, planes, (min(xs), min(ys), z), (max(xs), max(ys), z + h), **kw)
