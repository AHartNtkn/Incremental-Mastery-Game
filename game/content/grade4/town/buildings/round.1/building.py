"""Round to a place: a toy-block coaster over a wooden hill, from the station at 30 up to 35 and down to the station at
40. The car at 37 is past halfway, so it rolls on to 40. The upgrades make it a painted fairground ride."""
import math

HALF = 3.8                  # where the track has come down level
LOW, HIGH = 2.75, 5.9       # the track: at the stations and at the crest
FOOT, TOP = 2.3, 4.0        # the hill under it, likewise
END = 5.75                  # the ends of the track
SIDE = 3.35                 # where the hill meets the stations
DEEP = .6                   # the hill is thin, so that the trestle shows against what is behind it
STATION = 4.6
PLATFORM = 1.4              # how far back a station reaches
YELLOW = "#ffd414"


def bump(x):
    return (1 + math.cos(math.pi * min(1, abs(x) / HALF))) / 2


def rail(x):
    return LOW + (HIGH - LOW) * bump(x)


def hilltop(x):
    return FOOT + (TOP - FOOT) * bump(x)


def pieces(extra=()):
    """The x's that cut the hill into narrow slices, with `extra` cuts among them."""
    return sorted({*(-SIDE + i * 2 * SIDE / 44 for i in range(45)), *extra, 0.0})


def hill(k):
    xs = pieces()
    for a, b in zip(xs, xs[1:]):
        za, zb = hilltop(a), hilltop(b)
        slope = (zb - za) / (b - a)
        long = math.hypot(slope, 1)
        k.poly("lightwood", [((-1, 0, 0), -a), ((1, 0, 0), b), ((0, -1, 0), 0), ((0, 1, 0), DEEP), ((0, 0, -1), 0),
                             ((-slope / long, 0, 1 / long), (za - slope * a) / long)], (a, 0, 0), (b, DEEP, max(za, zb)))


def supports(k):
    for x in (-2.5, -1.25, 0, 1.25, 2.5):
        k.box("darkwood", x, -.12, hilltop(x) - .1, .24, .2, rail(x) - hilltop(x), no_shadow=True)


def track(k):
    xs = [-END] + [-HALF + i * 2 * HALF / 60 for i in range(61)] + [END]
    for a, b in zip(xs, xs[1:]):
        k.leaning("darkwood", a, rail(a) - .1, b, rail(b) - .1, -.18, .2, .4, no_shadow=True)
        k.leaning("cream", a, rail(a) + .17, b, rail(b) + .17, -.22, .36, .46, no_shadow=True)


def station(k, side):
    """A round number's platform, its number on the front."""
    x = side * STATION
    k.box("greenblock" if side < 0 else "redblock", x, -.45, 0, 2.6, PLATFORM + .45, FOOT)
    k.box("cream", x, -.53, FOOT - .2, 2.74, PLATFORM + .6, .2)
    board(k, "30" if side < 0 else "40", x, -.45, .3)


def board(k, text, x, y, z, mat="white", **kw):
    k.box("darkwood", x, y - .1, z, 1.8, .12, 1.7, no_shadow=True)
    k.box(mat, x, y - .16, z + .1, 1.6, .12, 1.5, text=text, ink="black", letter=2, no_shadow=True, **kw)


def car(k, side, text):
    """A round coaster car on the track, its number painted on it. side is -1 on the climb from 30, 1 on the way to 40."""
    at = side * .8
    slope = (rail(at + .05) - rail(at - .05)) / .1
    c = 1 / math.hypot(slope, 1)
    s = slope * c
    on = lambda along, up: (at + along * c - up * s, rail(at) + along * s + up * c)
    paint = dict(colour=YELLOW, no_shadow=True)
    lift = lambda y: -.22 - y           # keeps a part that stands before the rail from looking sunk below it
    x, z = on(-side * .72, 2.3)         # the high seat back, on the uphill end
    k.disc("yellow", x, -.5, z + lift(-.5), .46, .3, **paint)
    for along in (-.25, 0, .25):
        x, z = on(along, 1.75)
        k.disc("yellow", x, -.58, z + lift(-.58), .9, .4, **paint)
    x, z = on(0, 1.75)
    k.box("yellow", x, -.75, z + lift(-.75) - .73, 1.46, .1, 1.46, text=text, ink="black", letter=2, **paint)
    (x0, z0), (x1, z1) = on(-.9, .9), on(.9, .9)
    k.leaning("red", x0, z0 + lift(-.8), x1, z1 + lift(-.8), -.8, .34, .3, no_shadow=True)    # the chassis
    for along in (-.62, .62):
        x, z = on(along, .45)
        k.disc("black", x, -.9, z + lift(-.9), .4, .3, no_shadow=True)
        k.disc("cream", x, -.96, z + lift(-.9), .15, .08, no_shadow=True)


def crest(k):
    """The halfway mark."""
    k.box("darkwood", 0, .6, TOP, .24, .2, HIGH + 1.9 - TOP, no_shadow=True)
    board(k, "35", 0, .55, HIGH + 1.8, "yellow", colour=YELLOW)


def fittings(k):
    """What the upgrades will dress: shuttered windows, a board over the door and a round window."""
    for x in (-1.7, 1.7):
        k.box("darkwood", x, -.1, .41, 1.2, .1, 1.38, no_shadow=True)
        k.box("wood", x, -.16, .55, .9, .1, 1.1, no_shadow=True)
        k.box("darkwood", x, -.18, .55, .1, .06, 1.1, no_shadow=True)
    k.box("card", 0, -.1, 1.9, 1.6, .1, .8, no_shadow=True)
    k.disc("darkwood", 0, -.1, 3.45, .86, .1, no_shadow=True)      # a round window under the crest
    k.disc("window", 0, -.13, 3.45, .7, .03, no_shadow=True)


def draw(k):
    hill(k)
    for side in (-1, 1):
        station(k, side)
    supports(k)
    track(k)
    k.door(0, 0, mat="door")
    fittings(k)
    crest(k)
    car(k, 1, "37")
