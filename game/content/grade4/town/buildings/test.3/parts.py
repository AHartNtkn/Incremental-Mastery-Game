"""The scoop house's shared shapes: a number's digits go into a giant funnel, and come out as cones of three scoops each."""

CONES = ((-2.75, "pink", "ham"), (0, "cream", "tape"), (2.75, "cocoa", "chocolate"))


def front(k, mat, y, d, z0, z1, w0, w1, **kw):
    """A flat shape facing us, half-width w0 at z0 and w1 at z1."""
    s = (w1 - w0) / (z1 - z0)
    n = (1 + s * s) ** .5
    w = max(w0, w1)
    k.poly(mat, [((1 / n, 0, -s / n), (w0 - s * z0) / n), ((-1 / n, 0, -s / n), (w0 - s * z0) / n), ((0, -1, 0), -y), ((0, 1, 0), y + d),
                 ((0, 0, -1), -z0), ((0, 0, 1), z1)], (-w, y, z0), (w, y + d, z1), **kw)


def scoops(x):
    """Where the three scoops of the cone at x sit, each a little nearer than the one under it: (x, y, z, r)."""
    for i, (dx, r) in enumerate(((0, .82), (-.1, .74), (.08, .66))):
        y = -.5 - .24 * i
        yield x + dx, y, 4.65 + 1.08 * i - y, r


def cones(k):
    for x, mat, edge in CONES:
        k.at(x, 0)
        front(k, "bread", -.7, .25, 2.4, 4.4, .06, .92)
        front(k, "card", -.8, .1, 4.15, 4.5, 1.02, 1.02)
        for side in (-1, 1):   # the waffle's criss-cross
            k.leaning("card", -.45 * side, 3.3, .5 * side, 4.1, -.74, .14, .06)
        k.at(0, 0)
        for a, y, z, r in scoops(x):
            k.ball(edge, a, y - .04, z - r * .38, r * 1.04, .34)   # the ruffle a scoop leaves at its foot
            k.ball(mat, a, y, z, r, .74)
