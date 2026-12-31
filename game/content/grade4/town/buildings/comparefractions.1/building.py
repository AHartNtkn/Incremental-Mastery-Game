"""Compare two fractions: the sausage-dog races. A wooden race house with two buns of one length, one cut in thirds and one
in fifths, and a sausage dog on each, gone two thirds of the way on one and four fifths on the other. Its upgrades paint it,
roof it, toast the buns as far as each dog has got and set up the start and the finish."""

X0, L = -3.22, 6.3             # where both buns start, and how long a whole one is
H1, H2 = 2.1, 4.45             # the two floors' tops
LANES = ((0.0, H1 + .2, 2, 3), (1.6, H2 + .2, 4, 5))     # each lane's front, foot, pieces passed and pieces in all
PAINT_X = -3.38, 3.14          # how far the paint goes, clear of the two posts
SAUSAGE, EAR, MUZZLE = "#b0522f", "#5a3028", "#e39a55"


class Unshadowed:
    """Draws without casting shadows: the buns under the dogs are what is read."""

    def __init__(self, k):
        self.k = k

    def __getattr__(self, name):
        return lambda *a, **kw: getattr(self.k, name)(*a, **{**kw, "no_shadow": True})


def piece(k, x, y, z, w, colour, top):
    """One piece of bun: fat, round at both ends, with a paler top."""
    end = w / 2 - .43
    k.box("bread", x, y + .1, z, w - .34, .7, .4, colour=colour, no_shadow=True)
    k.rod("bread", x, y + .43, z + .56, .46, 2 * end, colour=colour, no_shadow=True)
    for s in (-1, 1):
        k.ball("bread", x + s * end, y + .43, z + .56, .45, colour=colour, no_shadow=True)
    k.rod("bread", x, y + .26, z + .82, .22, w - .46, colour=top, no_shadow=True)


def bun_pieces(parts, n):
    p = L / n
    return [(X0 + (i + .5) * p, p - .2, i < parts) for i in range(n)]


def nose_of(parts, n):
    return X0 + parts * L / n


def dog(k, y, z, parts, n):
    """A sausage dog; its nose is exactly at the end of its last piece."""
    nose = nose_of(parts, n)
    zc = z + .95
    head = nose - 1.12
    a, b = X0 + .12, head - .05
    k.rod("crust", (a + b) / 2, y, zc, .52, b - a - .7, colour=SAUSAGE)
    for e in (a + .42, b - .3):
        k.ball("crust", e, y, zc, .52, colour=SAUSAGE)
    for x in (X0 + .45, X0 + 1.05, head - .6, head):
        k.box("crust", x, y - .35, z, .3, .3, .65, colour=SAUSAGE)
    k.leaning("crust", X0 + .34, zc + .2, X0 + .04, zc + 1.1, y - .1, .22, .22, colour=SAUSAGE)
    # the head in profile: a hanging ear well back, one big eye, a long snout with its nose on top of the tip
    hz = zc + .72
    k.ball("crust", head, y - .1, hz, .76, colour=SAUSAGE)
    k.rod("crust", head + .66, y - .75, hz - .22, .32, .56, colour=MUZZLE)
    k.ball("crust", nose - .3, y - .75, hz - .22, .32, colour=MUZZLE)
    k.ball("black", nose - .2, y - 1.0, hz - .06, .21)
    k.box("black", head + .72, y - 1.12, hz - .46, .5, .08, .14)
    k.box("red", head + .62, y - 1.1, hz - .72, .26, .08, .26)
    k.box("white", head + .12, y - .98, hz + .1, .44, .1, .52)
    k.box("black", head + .24, y - 1.04, hz + .12, .24, .08, .36)
    k.ball("chocolate", head - .7, y - .6, hz - .12, .27, 2.2, colour=EAR)


def draw(k):
    # the wooden house: a step for each lane
    k.box("lightwood", -.1, 0, 0, 6.8, 4, H1)
    k.box("cream", -.1, -.12, H1, 6.9, 4.1, .2)
    k.box("lightwood", -.1, 1.7, H1, 6.8, 2.3, H2 - H1)
    k.box("cream", -.1, 1.58, H2, 6.9, 2.5, .2)
    k.door(0, 0, h=1.7)
    for x in (-2.05, 2.05):
        k.window(x, 0, .6, 1.1, 1.0)
    for y, z, parts, n in LANES:
        k.box("chocolate", X0 + L / 2, y + .5, z, L - .3, .3, .7, no_shadow=True)
        for x, w, _ in bun_pieces(parts, n):
            piece(k, x, y, z, w, "#dcae74", "#e9dabc")
        dog(Unshadowed(k), y + .25, z + 1.0, parts, n)
