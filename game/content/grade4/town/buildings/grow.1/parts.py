"""What the great flower pot's drawings share: the flat leaves, the pots and where each equal step is."""
import math

STEP, FIRST = 1.35, 5.1
TOP = FIRST + 2 * STEP


def slab(k, mat, pts, y, d, **kw):
    """A flat shape facing us: the corners (x, z), going round anticlockwise, d deep."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        L = ((bx - ax) ** 2 + (bz - az) ** 2) ** .5
        n = ((bz - az) / L, 0, -(bx - ax) / L)
        planes.append((n, n[0] * ax + n[2] * az))
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + d, max(zs)), **kw)


def leaf(k, side, x0, z, y, length, high, mat, vein):
    """A pointed leaf held out from the stem, lifting a little toward its tip."""
    shape = [(0, -.1), (.3, -.34), (.68, -.3), (1, .38), (.62, .56), (.28, .46)]
    pts = [(x0 + side * a * length, z + b * high) for a, b in shape]
    slab(k, mat, pts if side > 0 else pts[::-1], y, .3)
    k.leaning(vein, x0, z, x0 + side * length * .8, z + .25 * high, y - .04, .14, .1, no_shadow=True)


def pot(k, x, y, z, low, high, h, lip, rim, d):
    """A flower pot seen from the front, its corners turned away so that it looks round."""
    def body(hw0, hw1, z0, hh, y0, depth):
        a, c = .42 * hw1, .75
        for x0, x1, t0, t1, back in ((-hw0 + .42 * hw0, hw0 - .42 * hw0, -hw1 + a, hw1 - a, 0),
                                     (-hw0, -hw0 + .42 * hw0, -hw1, -hw1 + a, c), (hw0 - .42 * hw0, hw0, hw1 - a, hw1, -c)):
            if not back:
                slab(k, "terracotta", [(x + x0, z0), (x + x1, z0), (x + t1, z0 + hh), (x + t0, z0 + hh)], y0, depth)
                continue
            # a turned corner: its front slopes away to the outside
            s = 1 if back < 0 else -1
            inner = x + (x0 if s > 0 else x1)
            L = (1 + c * c) ** .5
            n = (s * c / L, -1 / L, 0)
            oz = (hw1 - hw0) / hh
            m = (1, 0, -oz) if s > 0 else (-1, 0, -oz)
            ml = (1 + oz * oz) ** .5
            planes = [(n, n[0] * inner + n[1] * y0), ((0, 1, 0), y0 + depth), ((0, 0, -1), -z0), ((0, 0, 1), z0 + hh),
                      ((-s, 0, 0), -s * inner), ((m[0] / ml, 0, m[2] / ml), (m[0] * (x + s * hw0) + m[2] * z0) / ml)]
            k.poly("terracotta", planes, (x - max(hw0, hw1), y0, z0), (x + max(hw0, hw1), y0 + depth, z0 + hh))
    body(low, high, z, h, y, d)
    body(lip, lip, z + h, rim, y - .25, d + .25)
    k.box("soil", x, y + .1, z + h + rim - .02, lip * 1.7, d - .35, .06)


def great_leaves(k, n, length):
    """The pair of great leaves tied on at the n-th step."""
    for side in (-1, 1):
        leaf(k, side, side * .3, FIRST + n * STEP, .15, length, .95, "lettuce", "lightleaf")


def wing(k, side):
    """A little pot house at one side, with its own young plant."""
    x = side * 3.14
    pot(k, x, -.35, 0, .52, .72, 1.55, .84, .42, 1.0)
    k.window(x, -.4, .55, .55, .65)
    k.cyl("leaf", x, .15, 1.95, .14, 1.4)
    for s in (-1, 1):
        leaf(k, s, x, 2.7, 0, .7, .9, "lettuce", "lightleaf")
    k.ball("pink", x, .05, 3.5, .34)
