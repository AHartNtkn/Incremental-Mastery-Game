"""What the swing boat's pieces share: the protractor's geometry, and flat pieces with any corners."""
import math

K = 10 / 7          # a circle must be drawn taller than wide to look round from 45 degrees
CZ = 7.6            # the protractor's middle
R, IN = 2.25, 1.55  # its rim
L = 3.0             # the arms, reaching past the rim so the boat hangs clear below it
T1, T2 = 45, 105    # the two arms, degrees down from the right: 60 apart


def slab(k, mat, pts, y, d, **kw):
    """A flat piece with these corners (x, z), as thick as d."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    mx, mz = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        nx, nz = bz - az, ax - bx
        n = math.hypot(nx, nz)
        nx, nz = nx / n, nz / n
        if nx * (mx - ax) + nz * (mz - az) > 0:
            nx, nz = -nx, -nz
        planes.append(((nx, 0, nz), nx * ax + nz * az))
    k.poly(mat, planes, (min(p[0] for p in pts), y, min(p[1] for p in pts)), (max(p[0] for p in pts), y + d, max(p[1] for p in pts)), **kw)


def at(r, t):
    t = math.radians(t)
    return r * math.cos(t), CZ - r * K * math.sin(t)


def rim(k, y, colour, lit):
    """The protractor's rim, open inside, the stretch between the arms in its own colour, marked evenly every 15 degrees."""
    for t in range(0, 180, 5):
        c = lit if T1 <= t < T2 else colour
        slab(k, "white", [at(IN, t), at(R, t), at(R, t + 5), at(IN, t + 5)], y, .2, colour=c)
    for t in range(15, 180, 15):
        (x0, z0), (x1, z1) = at(R - (.6 if t % 45 == 0 else .42), t), at(R - .04, t)
        k.leaning("navy", x0, z0, x1, z1, y - .08, .13, .08, no_shadow=True)


def boat(k, hull, grand):
    """The boat slung between the ends of the arms, tipped as they are; the grand one has high curled ends."""
    (ax, az), (bx, bz) = at(L, T2), at(L, T1)
    mx, mz = (ax + bx) / 2, (az + bz) / 2
    lean = math.atan2((bz - az) / K, bx - ax)
    a = math.hypot(bx - ax, (bz - az) / K) / 2
    c, s = math.cos(lean), math.sin(lean)
    spot = lambda u, v: (mx + u * c - v * s, mz + (u * s + v * c) * K)

    def shape(mat, pts, y, d, **kw):          # (along the boat, above the arms' ends), turned as it is seen
        slab(k, mat, [spot(u, v) for u, v in pts], y, d, no_shadow=True, **kw)

    y = -.6 if grand else -.55
    shape(hull, [(-a - .1, .1), (-a + .45, -.55), (a - .45, -.55), (a + .1, .1)], y, .5, **({"colour": "#ff6a55"} if grand else {}))
    if not grand:
        shape("cream", [(-a - .15, -.02), (a + .15, -.02), (a + .15, .2), (-a - .15, .2)], -.58, .05)
        return
    for e in (-1, 1):
        shape("red", [(e * (a - .5), .1), (e * (a + .1), .1), (e * (a + .65), .85), (e * (a + .2), .85)], y, .5, colour="#ff6a55")
        x, z = spot(e * (a + .45), 1.05)
        k.disc("lamp", x, -.68, z, .32, .15, no_shadow=True)
    shape("white", [(-a - .2, -.02), (a + .2, -.02), (a + .2, .25), (-a - .2, .25)], -.66, .1)
    for u in (-a * .55, 0, a * .55):
        x, z = spot(u, -.27)
        k.disc("lamp", x, -.68, z, .19, .1, no_shadow=True)
