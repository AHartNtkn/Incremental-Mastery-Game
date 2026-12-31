"""Round to a place: the rounding hill, a block coaster from 30 up over 35 and down to 40; the car marked 37 rolls on to 40."""
import math

HALF, LOW, HIGH = 2.85, 2.3, 6.8     # the hill's half width, and the heights of its feet and its crest


def top(x):
    return LOW + (HIGH - LOW) * (1 + math.cos(math.pi * max(-1, min(1, x / HALF)))) / 2


def number(k, text, x, y, z, mat="white"):
    """A board with a number twice the usual size, to be read from the street."""
    k.box("darkwood", x, y - .1, z, 1.9, .12, 1.75)
    k.box(mat, x, y - .16, z + .1, 1.7, .12, 1.55, text=text, ink="black", letter=2)


def station(k, x, mat, text, flag):
    """A round number's stop at the foot of the hill."""
    k.box(mat + "block", x, -.3, 0, 2.05, 2.6, 2.45)
    k.box("cream", x, -.4, 2.35, 2.2, 2.8, .25)
    k.pyramid(mat + "block", x, -.3, 2.6, 2.05, 2.6, 1.15)
    number(k, text, x, -.3, .35)
    k.flag(x + .1 if flag > 0 else x - 1.0, .9, 3.2, mat, 2.1)


def rider(k, x, z, hair):
    """A head and a waving arm, seen over the side of the car."""
    k.ball(hair, x, .25, z + .14, .48)
    k.ball("bread", x, 0, z, .4)
    for eye in (-.15, .15):
        k.box("black", x + eye, -.45, z, .1, .1, .2)


def hill(k):
    n = 14
    w = 2 * HALF / n
    for i in range(n):
        a, b = -HALF + i * w, -HALF + (i + 1) * w
        za, zb = top(a), top(b)
        slope = (zb - za) / w
        long = math.hypot(slope, 1)
        k.poly("green" if i < n // 2 else "red", [((-1, 0, 0), -a), ((1, 0, 0), b), ((0, -1, 0), -.5), ((0, 1, 0), 2.1), ((0, 0, -1), 0),
                                                    ((-slope / long, 0, 1 / long), (za - slope * a) / long)],
               (a, .5, 0), (b, 2.1, max(za, zb)))
        k.leaning("darkwood", a, za + .12, b, zb + .12, .25, .42, 1.95)
    for i in range(14):   # sleepers across the track
        x = -HALF + (i + .5) * w
        k.leaning("cream", x - .08, top(x - .08) + .2, x + .08, top(x + .08) + .2, .22, .34, 1.95)
    for z in (2.0, 3.4, 4.8):   # joins of the blocks the hill is stacked from
        edge = HALF * math.acos(max(-1, min(1, 2 * (z + .3 - LOW) / (HIGH - LOW) - 1))) / math.pi if z + .3 > LOW else HALF
        k.box("cream", 0, .46, z, 2 * edge, .1, .14)
    for x, z in ((-1.1, 2.1), (1.1, 2.1), (0, 3.5)):   # and between one block and the next
        k.box("cream", x, .46, z, .14, .1, 1.3)


def car(k):
    """Past the crest and on its way down to 40, its riders' hands in the air."""
    x, lean = 1.33, math.radians(-35)
    c, n = (math.cos(lean), math.sin(lean)), (-math.sin(lean), math.cos(lean))
    z = top(x) + .5
    on = lambda along, up: (x + along * c[0] + up * n[0], z + along * c[1] + up * n[1])
    for along, hair in ((-.6, "darkwood"), (.65, "orange")):
        hx, hz = on(along, 2.35)
        for side in (-1, 1):
            k.leaning("white", hx + side * .2, hz - .35, hx + side * .68, hz + .2, .1, .3, .24)
            k.ball("bread", hx + side * .74, .15, hz + .38, .22)
        rider(k, hx, hz + .15, hair)
    (x0, z0), (x1, z1) = on(-1.3, 1.15), on(1.3, 1.15)
    k.leaning("blue", x0, z0, x1, z1, -.2, 1.4, 1.1)
    for along in (-1.02, 1.02):
        wx, wz = on(along, .12)
        k.disc("black", wx, -.25, wz, .38, .3)
        k.disc("metal", wx, -.3, wz, .15, .1)
    wx, wz = on(.05, 1.25)
    k.box("white", wx, -.55, wz - .7, 1.6, .12, 1.45, text="37", ink="black", letter=2)


def draw(k):
    hill(k)
    station(k, -3.55, "green", "30", -1)
    station(k, 3.55, "red", "40", 1)
    k.door(0, .5, mat="blue")
    k.windows((-1.75, 1.75), .5, .55, .85, .95)
    # the half way mark, on the crest
    k.box("black", 0, 1.5, HIGH, .2, .2, 1.2)
    number(k, "35", 0, 1.4, HIGH + 1.0)
    car(k)
