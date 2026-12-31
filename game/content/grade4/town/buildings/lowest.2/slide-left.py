"""The left slide: a long thin curl of pencil shaving, from a little red-roofed hatch down to a soft mat."""
import math

S = -1
TOP = 6.79


def at(f):
    """The middle of the ribbon, f of the way down."""
    return S * (3.74 - .4 * math.cos(3 * math.pi * f)), 1.6 - 3.0 * f, .14 + (TOP - .14) * (1 - f) ** 1.2


def draw(k):
    def run(mat, a, b, w, thick, lift=0.0, **kw):
        """A sloping strip from a to b, w wide: a smooth length of slide."""
        (x0, y0, z0), (x1, y1, z1) = a, b   # a is the back, higher end
        m, n = (x0 - x1) / (y0 - y1), (z0 - z1) / (y0 - y1)
        cx, cz = x1 - m * y1, z1 - n * y1 + lift
        k.poly(mat, [((0, -n, 1), cz), ((0, n, -1), thick - cz), ((0, -1, 0), -y1), ((0, 1, 0), y0),
                     ((1, -m, 0), cx + w / 2), ((-1, m, 0), w / 2 - cx)],
               (min(x0, x1) - w / 2, y1, z1 + lift - thick), (max(x0, x1) + w / 2, y0, z0 + lift), **kw)

    # the end of the shaving, curled round under the landing
    for mat, r, out in (("red", .62, 0), ("bread", .46, .04), ("crust", .28, .08), ("bread", .14, .12)):
        k.disc(mat, S * 4.33, 1.75 - out, 5.7, r, .2, no_shadow=True)

    k.cyl("lightwood", S * 3.5, 1.3, 0, .16, 4.2)
    N = 36
    for i in range(N):
        a, b = at(i / N), at((i + 1) / N)
        run("bread", a, b, 1.0, .12)
        shift = lambda p, d: (p[0] + S * d, p[1], p[2])
        run("crust", shift(a, -.5), shift(b, -.5), .14, .18, .1)
        run("red", shift(a, .52), shift(b, .52), .2, .2, .12)
    # the paint's scalloped edge
    N = 17
    for i in range(N):
        x, y, z = at((i + .5) / N)
        k.ball("red", x + S * .62, y, z + .08, .2, no_shadow=True)

    # where a rider gets on: a landing and a little hatch out of the tower
    k.box("bread", S * 3.115, 1.5, TOP - .14, 1.33, .9, .16)   # it runs right up to the roof
    k.box("cream", S * 3.05, 2.2, TOP, 1.0, .2, .8)
    k.box("black", S * 3.05, 2.14, TOP, .66, .1, .64)
    k.gable("red", S * 3.05, 2.05, TOP + .8, 1.1, .4, .4)

    k.on_ground(lambda: k.box("blue", S * 3.75, -2.0, 0, 2.3, .8, .14))
