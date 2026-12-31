"""Compare fractions at a glance: the melon seesaw. A wedge-of-cheese house holds up a baguette; 3/4 of a melon
outweighs 3/8 of one: as many pieces, but bigger ones."""
import math

TILT, PIVOT, END = .38, 5.15, 3.05   # the baguette's rise to the right, its middle, and where the plates are


def sector(k, mat, x, y, z, r, h, a0, a1, gap=.07, **kw):
    """A slice of a round thing lying flat, from angle a0 to a1 (degrees, 0 to the right, 90 away)."""
    a, b = math.radians(a0), math.radians(a1)
    planes = [((math.sin(a), -math.cos(a), 0), math.sin(a) * x - math.cos(a) * y - gap),
              ((-math.sin(b), math.cos(b), 0), -math.sin(b) * x + math.cos(b) * y - gap)]
    n = max(2, int((a1 - a0) / 12))
    for i in range(n):
        m = a + (b - a) * (i + .5) / n
        c, s = math.cos(m), math.sin(m)
        planes.append(((c, s, 0), c * x + s * y + r * math.cos((b - a) / n / 2)))
    planes += [((0, 0, 1), z + h), ((0, 0, -1), -z)]
    k.poly(mat, planes, (x - r, y - r, z), (x + r, y + r, z + h), **kw)


def slices(k, x, y, z, r, angles, out):
    """Wedges of melon, each pushed `out` from the middle so that it is seen to be one piece."""
    for a0, a1 in angles:
        m, step = math.radians((a0 + a1) / 2), math.radians(a1 - a0)
        px, py = x + out * math.cos(m), y + out * math.sin(m)
        sector(k, "green", px, py, z, r, .3, a0, a1)
        sector(k, "cream", px, py, z + .3, r - .06, .1, a0, a1)
        sector(k, "apple", px, py, z + .4, r - .2, .16, a0, a1)
        seeds = [(m, .6)] if a1 - a0 < 60 else [(m - step * .2, .55), (m + step * .2, .55)]
        for t, d in seeds:
            k.box("black", px + r * d * math.cos(t), py + r * d * math.sin(t) - .1, z + .44, .2, .2, .14, no_shadow=True)


def draw(k):
    # the wedge of cheese that holds it all up
    W, H = 3.2, PIVOT - .35
    l = math.hypot(H, W)
    nx, nz = H / l, W / l
    k.poly("cheese", [((nx, 0, nz), nx * W), ((-nx, 0, nz), nx * W), ((0, -1, 0), 0), ((0, 1, 0), 2.4), ((0, 0, -1), 0), ((0, 0, 1), H)],
           (-W, 0, 0), (W, 2.4, H), colour="#fff020")
    for x, z, r in ((-1.45, 1.95, .2), (2.25, .42, .18)):
        k.disc("cheese", x, -.02, z, r, .03, colour="#f08c20")
    k.door(0, 0)

    # a baguette over its point
    X = 4.35
    k.leaning("bread", -X, PIVOT - TILT * X, X, PIVOT + TILT * X, .15, .95, .9, colour="#ee9c3c")
    for s in (-1, 1):
        k.ball("bread", s * X, .6, PIVOT + s * TILT * X, .5, colour="#ee9c3c")
    for x in (-4.0, -2.85, -1.7, -.6, .55, 1.7, 2.85, 3.9):
        z = PIVOT + TILT * x
        k.leaning("cream", x - .18, z - .28, x + .22, z + .34, .07, .24, .1, no_shadow=True)
        for i in range(6):
            a = x - .1 + .08 * i
            k.ball("cream", a, .2 + .15 * i, PIVOT + TILT * a + .47, .14, no_shadow=True)

    # as many pieces each end, and the bigger ones weigh it down
    for s, angles, out in ((-1, [(90, 180), (180, 270), (270, 360)], .06), (1, [(202.5, 247.5), (247.5, 292.5), (292.5, 337.5)], .38)):
        x, zb = s * END, PIVOT + s * TILT * END
        k.cyl("metal", x, .7, zb, .32, .65)
        k.cyl("white", x, 1.5, zb + .6, 1.8, .3)
        slices(k, x, 1.5 + (.45 if s > 0 else 0), zb + .9, 1.72 if s < 0 else 1.68, angles, out)

    # how much is on each plate
    for s, text in ((-1, "3/4"), (1, "3/8")):
        x, top = s * END, PIVOT + s * TILT * END + .6
        k.box("black", x, -.34, top - .2, .14, .06, .25)
        k.box("white", x, -.45, top - 1.75, 2.8, .1, 1.65, text=text, letter=2, colour="#ffffff")
