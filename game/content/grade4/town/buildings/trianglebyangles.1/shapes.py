"""What the sailing boat's pieces share: flat triangles that lean back to catch the sun, each sail with its widest corner marked."""
import math

LEAN = .55  # the sails lean back a little, to catch the sun


def planes_of(pts, y, d, lean=0.0):
    """A flat triangle (or any convex shape) standing at y, d deep, from its (x, z) corners; lean tips it away from z = 3."""
    cx, cz = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    out = []
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        nx, nz = bz - az, ax - bx
        l = math.hypot(nx, nz)
        nx, nz = nx / l, nz / l
        if nx * (cx - ax) + nz * (cz - az) > 0:
            nx, nz = -nx, -nz
        out.append(((nx, 0, nz), nx * ax + nz * az))
    l = math.hypot(1, lean)
    out += [((0, -1 / l, lean / l), -(y - lean * 3) / l), ((0, 1 / l, -lean / l), (y - lean * 3 + d) / l)]
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    return out, (min(xs), y + lean * (min(zs) - 3), min(zs)), (max(xs), y + d + lean * (max(zs) - 3), max(zs))


def shape(k, mat, pts, y, d=.2, lean=0.0, **kw):
    p, lo, hi = planes_of(pts, y, d, lean)
    k.poly(mat, p, lo, hi, **kw)


def patch(k, mat, pts, i, r, y):
    """The mark of the corner i: a square for a square corner, else round."""
    p, lo, hi = planes_of(pts, y, .1, LEAN)
    ax, az = pts[i]
    u = [(pts[j][0] - ax, pts[j][1] - az) for j in range(3) if j != i]
    a0, a1 = (math.atan2(v[1], v[0]) for v in u)
    turn = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
    if abs(abs(turn) - math.pi / 2) < .02:
        for v in u:
            l = math.hypot(*v)
            p.append(((v[0] / l, 0, v[1] / l), (v[0] * ax + v[1] * az) / l + r))
    else:
        for n in range(9):
            a = a0 + turn * n / 8
            nx, nz = math.cos(a), math.sin(a)
            p.append(((nx, 0, nz), nx * ax + nz * az + r))
    k.poly(mat, p, lo, hi, no_shadow=True)


def sail(k, pts, i, r, y):
    shape(k, "red", pts, y, lean=LEAN, no_shadow=True)
    patch(k, "yellow", pts, i, r, y - .12)
