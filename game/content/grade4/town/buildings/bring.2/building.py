"""Long division: a packing house with a stock rack. The lift brings the next lot down and a plain forked chute shares it
into three tubs, two balls each, and the one that will not go round waits on its own saucer. Its upgrades make it a house of
three golden slides and three big ball tubs."""
import math

TUBS = (-4.45, 0, 4.45)                       # where each share lands
SLIDES = ((-1.5, -4.45), (0, 0), (1.5, 4.45))  # each slide's x at the landing and at its tub
TOP, FOOT, END = 4.6, 1.2, 1.5                 # the line every slide follows, from z to z, and where it stops
LEAN = math.sin(math.pi / 4)                   # a unit of height, as seen
DOOR = -2.2
TUB_R, TUB_Y = .85, -.85                        # the big tubs, which the deck is cut to fit
WINDOW = 1.9


def band(k, mat, a, b, y, half, off=0.0, clip=0, foot=END, top=TOP, **kw):
    """A flat strip facing us along the line from x a at TOP to x b at FOOT, `half` wide as seen and `off` to its side.
    clip keeps a side strip off the middle one: -1 stays left of it, 1 right."""
    dx, dz = b - a, (FOOT - TOP) * LEAN
    long = math.hypot(dx, dz)
    nx, nz = -dz / long, dx / long             # across the strip, as seen
    size = math.hypot(nx, nz * LEAN)
    n = (nx / size, 0, nz * LEAN / size)
    d = (nx * a + nz * LEAN * TOP + off) / size
    planes = [(n, d + half / size), (tuple(-v for v in n), half / size - d), ((0, -1, 0), -y), ((0, 1, 0), y + .08), ((0, 0, 1), top), ((0, 0, -1), -foot)]
    if clip:
        planes.append(((-clip, 0, 0), -.76))
    k.poly(mat, planes, (min(a, b) - 1.5, y, foot), (max(a, b) + 1.5, y + .08, top), no_shadow=True, **kw)


def at_z(a, b, z):
    """A slide's x at height z."""
    return a + (b - a) * (TOP - z) / (TOP - FOOT)


def lot(k, w, h, rows):
    """The lot on the lift: a crate of balls on the landing."""
    k.box("card", 0, .45, 4.8, w, 1.0, h)
    k.box("cream", 0, .41, 4.8 + h * .28, w * .42, .08, h * .36)
    for y, z, n in rows:
        for i in range(n):
            k.ball("red", (i - (n - 1) / 2) * .56, y, 4.8 + h + z, .3)


def crate(k, x, y, z, w, h):
    k.box("card", x, y, z, w, 1.0, h)
    k.box("cream", x, y - .04, z + h * .28, w * .42, .08, h * .36)


def cat(k, x, y, z):
    k.ball("orange", x, y + .15, z + .42, .56)
    k.ball("cream", x, y - .28, z + .38, .28)
    k.ball("orange", x, y - .2, z + 1.12, .48)
    for side in (-1, 1):
        k.cone("orange", x + side * .32, y - .1, z + 1.4, .25, 0, .65)
        k.box("black", x + side * .22, y - .74, z + 1.14, .12, .1, .16)
        k.ball("cream", x + side * .24, y - .52, z + .1, .17)
    k.ball("cream", x, y - .62, z + .93, .17)
    k.box("orange", x + .55, y - .55, z - .7, .24, .2, 1.0)


def draw(k):
    # the packing house: one long low box and a calm flat roof
    k.box("teal", 0, 0, 0, 11.2, 3.4, 3.3)
    k.box("cream", 0, -.06, 3.05, 11.26, .1, .25)
    k.box("bread", 0, -.15, 3.3, 11.4, 3.65, .3)
    for y in (-.15, 3.3):
        k.box("cream", 0, y, 3.6, 11.4, .2, .18)
    for x in (-5.6, 5.6):
        k.box("cream", x, -.15, 3.6, .2, 3.65, .18)
    k.door(DOOR, 0)
    k.window(WINDOW, 0, .7, 1.1, 1.3)
    # the rack, the cat on its shelf
    for x in (-1.45, 1.45):
        k.box("purple", x, 1.0, 0, .3, .3, 9.4)
        k.box("purple", x, 2.2, 0, .3, .3, 9.4)
    k.box("purple", 0, 2.2, 9.1, 3.2, .3, .35)
    k.box("purple", 0, 1.0, 5.75, 3.2, 1.5, .25)
    cat(k, .72, 1.25, 6.0)
    # the lift's landing with the next lot, and the plain chute that shares it
    k.box("purple", 0, -.1, 4.45, 3.3, 1.5, .35)
    for x in (-1.15, 1.15):
        k.box("metal", x, .9, 4.8, .12, .1, 4.4)
    lot(k, 1.6, .55, ((.8, .15, 2), (1.2, .15, 1)))
    for (a, b), side in zip(SLIDES, (-1, 0, 1)):
        band(k, "lightwood", a, b, -.17, .34, clip=side, foot=1.0, top=4.4)
        for rail in (-.4, .4):
            band(k, "darkwood", a, b, -.19, .09, off=rail, clip=side, foot=1.0, top=4.4)
    # a small tub for each share
    for x in TUBS:
        k.cyl("cream", x, -.65, 0, .55, .95)
        k.cyl("purple", x, -.65, .24, .58, .3)
        k.cyl("white", x, -.65, .95, .61, .14)
        for side in (-1, 1):
            k.ball("red", x + side * .26, -.7, 1.28, .29)
    # and the one that will not go round
    k.cyl("brass", 2.2, -1.2, 0, .6, .18)
    k.cyl("cream", 2.2, -1.2, .18, .45, .07)
    k.ball("red", 2.2, -1.2, .6, .4)
