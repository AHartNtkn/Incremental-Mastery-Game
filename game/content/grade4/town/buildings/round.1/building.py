"""Round to a place: a block coaster from 30 up over 35 and down to 40. The car at 37 is past halfway, so it rolls on to 40."""
import math

HALF, LOW, HIGH = 2.85, 2.5, 5.0     # the hill's half width, and the heights of its feet and its crest
STEPS = 38                           # pieces of the curve
DEEP = 1.3                           # how deep the hill is; thin, so that its curve reads against the ground


def top(x):
    return LOW + (HIGH - LOW) * (1 + math.cos(math.pi * max(-1, min(1, x / HALF)))) / 2


def number(k, text, x, y, z, w=1.7, h=1.55, mat="white"):
    """A board with a number twice the usual size, to be read from the street."""
    k.box("darkwood", x, y - .1, z, w + .2, .12, h + .2)
    k.box(mat, x, y - .16, z + .1, w, .12, h, text=text, ink="black", letter=2)


def station(k, x, mat, text):
    """A round number's platform at the foot of the hill."""
    k.box(mat + "block", x, 0, 0, 1.8, 2.8, LOW - .2)
    k.box(mat + "block", x, 0, LOW - .25, 1.8, 2.8, .25)
    k.box("cream", x, -.06, LOW - .3, 1.92, .1, .2)
    number(k, text, x + (.04 if x > 0 else -.04), 0, .5, 1.5)


def hill(k):
    w = 2 * HALF / STEPS
    for i in range(STEPS):
        a, b = -HALF + i * w, -HALF + (i + 1) * w
        za, zb = top(a), top(b)
        slope = (zb - za) / w
        long = math.hypot(slope, 1)
        k.poly("green" if i < STEPS // 2 else "red",
               [((-1, 0, 0), -a), ((1, 0, 0), b), ((0, -1, 0), 0), ((0, 1, 0), DEEP), ((0, 0, -1), 0),
                ((-slope / long, 0, 1 / long), (za - slope * a) / long)],
               (a, 0, 0), (b, DEEP, max(za, zb)))


def joins(k):
    """The cream joins of the blocks the hill is stacked from."""
    for z in (2.3, 3.6):
        edge = HALF * math.acos(max(-1, min(1, 2 * (z + .3 - LOW) / (HIGH - LOW) - 1))) / math.pi if z + .3 > LOW else HALF
        k.box("cream", 0, -.04, z, 2 * edge, .1, .12)
    for x, z in ((-1.3, 2.42), (1.3, 2.42), (0, 3.72)):
        k.box("cream", x, -.04, z, .12, .1, min(1.2, top(x) - z - .1))


def rail(k):
    """The track: one bold cream line along the whole curve, platforms and all, on a dark bed."""
    xs = [-3.6] + [-HALF + i * 2 * HALF / STEPS for i in range(STEPS + 1)] + [3.6]
    for a, b in zip(xs, xs[1:]):
        k.leaning("darkwood", a, top(a) - .02, b, top(b) - .02, -.14, .22, .3)
        k.leaning("cream", a, top(a) + .2, b, top(b) + .2, -.18, .24, .34)
        k.leaning("cream", a, top(a) + .14, b, top(b) + .14, DEEP - .3, .2, .2)


def car(k, x, text, mat):
    """A little wagon on the slope, its number held up on a board."""
    slope = (top(x + .05) - top(x - .05)) / .1
    c = 1 / math.hypot(slope, 1)
    s = slope * c
    on = lambda along, up: (x + along * c - up * s, top(x) + along * s + up * c)
    def bar(mat, a, b, up, thick, y, d):
        (x0, z0), (x1, z1) = on(a, up), on(b, up)
        k.leaning(mat, x0, z0, x1, z1, y, thick, d)
    bar(mat, -.8, .8, 1.02, .8, -.5, .2)          # the tub
    bar("cream", -.9, .9, 1.46, .16, -.54, .24)   # its rim
    for along in (-.5, .5):
        wx, wz = on(along, .5)
        k.disc("black", wx, -.64, wz, .34, .2)
        k.disc("cream", wx, -.7, wz, .12, .08)
    k.box("darkwood", x, -.35, top(x) + 1.3, .2, .16, .8)
    number(k, text, x, -.35, top(x) + 1.9, 1.45, 1.55)


def draw(k):
    hill(k)
    station(k, -2.7, "green", "30")
    station(k, 2.7, "red", "40")
    joins(k)
    rail(k)
    k.door(0, 0, mat="blue")
    k.windows((-1.3, 1.3), 0, .65, .6, .9)
    # the half way mark, on the crest
    k.box("darkwood", 0, .5, HIGH, .24, .2, .7)
    number(k, "35", 0, .5, HIGH + .5, 1.5, 1.55, "lamp")
    car(k, 1.95, "37", "blue")
