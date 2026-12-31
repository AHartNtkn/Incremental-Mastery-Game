"""The window works' shapes: round things on the leaning face that holds the great window."""
import math

S = 1.099             # units of z to one of x, so that a circle on the leaning face is round on screen
TILT = .3             # the face leans back, to catch the sun
R, WALL = 2.5, 3.0    # the window's radius, and the gable's
CZ, Y = 5.15, 1.2      # the window's middle
LIFT = 3.0            # how far above its place the last pane hangs
GAP = (55, 125)
PARTS = ((125, 295, "#3f78c9", 0), (295, 415, "#3a9c97", 0), (GAP[0], GAP[1], "#8662b3", LIFT))   # from, to, sky, lift
LEAD = "navy"
ROOF = "orange"


def face(k, mat, points, depth=.1, front=0.0, lift=0.0, **kw):
    """A flat convex shape on the leaning face: points are (x, z), going counterclockwise; `front` brings it toward us."""
    cz = CZ + lift
    y = Y - front
    planes = []

    def plane(n, d):
        L = math.sqrt(sum(a * a for a in n))
        planes.append((tuple(a / L for a in n), d / L))

    for (x0, z0), (x1, z1) in zip(points, points[1:] + points[:1]):
        n = (z1 - z0, 0, x0 - x1)
        if abs(n[0]) + abs(n[2]) > 1e-9:
            plane(n, n[0] * x0 + n[2] * z0)
    plane((0, -1, TILT), -y + TILT * cz)
    plane((0, 1, -TILT), y + depth - TILT * cz)
    xs, zs = [p[0] for p in points], [p[1] for p in points]
    k.poly(mat, planes, (min(xs), y + TILT * (min(zs) - cz), min(zs)), (max(xs), y + depth + TILT * (max(zs) - cz), max(zs)), **kw)


def at(r, a, lift=0.0):
    t = math.radians(a)
    return (r * math.cos(t), CZ + lift + r * S * math.sin(t))


def arc(k, mat, a0, a1, r0, r1, inset=0.0, **kw):
    """A band of a circle from a0 to a1 degrees, its two straight ends set in by `inset`."""
    lift = kw.get("lift", 0.0)
    n = max(1, math.ceil((a1 - a0) / 10))
    for i in range(n):
        lo, hi = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n

        def point(r, a):
            if inset and r > 0:
                skew = math.degrees(math.asin(min(1, inset / r)))
                a = min(max(a, a0 + skew), a1 - skew)
            return at(r, a, lift)

        pts = [point(r0, lo), point(r1, lo), point(r1, hi), point(r0, hi)]
        pts = [p for j, p in enumerate(pts) if math.dist(p, pts[j - 1]) > 1e-6]
        if len(pts) >= 3:
            face(k, mat, pts, **kw)


def spot(k, mat, x, z, r, front, lift=0.0, **kw):
    face(k, mat, [(x + r * math.cos(j * math.tau / 16), z + r * S * math.sin(j * math.tau / 16)) for j in range(16)], front=front, lift=lift, **kw)


def wall(k, mat, inner, front, depth, short=0.0):
    """The gable about the window: round above its middle, straight sides below, open where the last pane goes."""
    def outer(a):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        r = WALL - short
        if s < 0:
            r = min((WALL - short) / max(abs(c), 1e-6), (CZ - 2.2) / (S * -s))
        return r

    for a0, a1 in ((GAP[1], 415),):
        n = math.ceil((a1 - a0) / 5)
        for i in range(n):
            lo, hi = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
            face(k, mat, [at(inner, lo), at(max(outer(lo), inner), lo), at(max(outer(hi), inner), hi), at(inner, hi)], depth, front)
