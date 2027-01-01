"""What the pieces of the smoothie bar share: a glass marked into equal parts, a wing with its tall glass, and the sizes.
The jar and both glasses hold a whole of the same height from the same foot, so their levels line up."""

MINT = dict(colour="#7fd0c4")
ROOF = dict(colour="#3f908c")
GLASS = dict(colour="#dcf6fb")
BERRY = dict(colour="#ff6a50")
MANGO = dict(colour="#ffe000")
MARK = dict(colour="#1e3986", no_shadow=True)

U = .72         # one sixth of a glassful
FOOT = 3.3      # where all three glassfuls begin
WHOLE = 6 * U
TOP = FOOT + WHOLE
ROOFTOP = 2.75  # the top of the house


def glass(k, x, y, low, high, d, parts, fill, lip=.2, ticks=-1):
    """A glass `low` wide at its foot and `high` at its brim, holding one whole, marked into `parts` equal parts.
    `fill` lists (how many sixths, colour) from the bottom up."""
    def slab(mat, z0, z1, front, deep, grow=0.0, **kw):
        a, b = [(low + (high - low) * (z - FOOT) / WHOLE) / 2 + grow for z in (z0, z1)]
        s = (b - a) / (z1 - z0)
        n = (1 + s * s) ** .5
        kw.setdefault("no_shadow", True)
        k.poly(mat, [((0, -1, 0), -front), ((0, 1, 0), front + deep), ((0, 0, -1), -z0), ((0, 0, 1), z1),
                     ((1 / n, 0, -s / n), (x + a - s * z0) / n), ((-1 / n, 0, -s / n), (a - x - s * z0) / n)],
               (x - max(a, b), front, z0), (x + max(a, b), front + deep, z1), **kw)
    z = FOOT
    for sixths, colour in fill:
        slab("white", z, z + sixths * U, y, d, **colour)
        z += sixths * U
    slab("white", z, TOP, y, d, **GLASS)
    for i in range(1, parts):
        at = FOOT + i * WHOLE / parts
        half = (low + (high - low) * (at - FOOT) / WHOLE) / 2                  # a measuring mark, from one side
        long = half * (1.1 if parts == 6 else 1.45)
        k.box("white", x + ticks * (half - long / 2), y - .1, at - .11, long, .08, .22, **MARK)
    slab("white", FOOT, TOP, y + .06, d - .1, grow=.14)          # the glass's own edge, down each side
    slab("white", TOP, TOP + lip, y - .1, d + .15, grow=.2)      # and its rim
    slab("white", TOP + lip - .03, TOP + lip + .01, y + .12, d - .3, grow=.02, colour="#5596c4")   # open at the top
    slab("white", FOOT - .2, FOOT, y - .1, d + .15, grow=.12)


def wing(k, side, parts, sixths, colour):
    """A wing of the house (side -1 left, 1 right) with a tall glass on it: a straw, and `sixths` sixths of a drink."""
    slope = .14                                                   # its outer side leans in, as a blender's foot does
    n = (1 + slope * slope) ** .5
    k.poly("white", [((0, -1, 0), .02), ((0, 1, 0), 2.48), ((0, 0, -1), 0), ((0, 0, 1), 2.5),
                     ((side / n, 0, slope / n), 4.35 / n), ((-side, 0, 0), -2.5)],
           (min(side * 2.5, side * 4.35), -.02, 0), (max(side * 2.5, side * 4.35), 2.48, 2.5), **MINT)
    k.box("white", side * 3.29, -.12, 2.5, 1.62, 2.7, .25, **ROOF)
    k.box("white", side * 3.29, -.16, 2.43, 1.62, .1, .16)
    k.window(side * 3.35, -.02, .7, .9, 1.1)

    x = side * 3.3
    k.box("white", x, .1, ROOFTOP, 1.0, 1.0, FOOT - ROOFTOP - .2)
    # a bent straw
    glass(k, x, .15, 1.0, 1.55, .9, parts, [(sixths, colour)], ticks=-side)
    # a bent straw, seen through the glass and out over its brim
    low = FOOT + sixths * U
    k.leaning("red", x - side * .05, low, x + side * .42, TOP + .5, -.02, .34, .1, no_shadow=True)
    k.leaning("red", x + side * .34, TOP + .42, x + side * 1.0, TOP + .55, -.04, .34, .1, no_shadow=True)
