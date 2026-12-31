"""Twelve chicks want a ride and each car takes three: a little wooden wheel with four cars, 12 on its hub, and the ticket hut."""
import math

R = 3.1                      # the wheel's half width
TALL = 1.38                  # height is seen shortened, so the wheel is drawn taller to look round
Y = 1.7                      # how far back the wheel stands
CZ = 5.5 - Y                 # its middle: standing further back raises it in the picture
ANGLES = (34, 146, 214, 326)
CAR = Y - .8                 # the cars' depth
HUT = -.2                    # the ticket hut's front


def at(deg, r=R):
    a = math.radians(deg)
    return r * math.cos(a), CZ + TALL * r * math.sin(a)


def ring(k, mat, r, thick, y, d, n=64, **kw):
    pts = [at(360 * i / n, r) for i in range(n + 1)]
    for (a, b), (c, e) in zip(pts, pts[1:]):
        k.leaning(mat, a, b, c, e, y, thick, d, **kw)


def round_face(k, mat, x, y, z, r, lowest=-1.0, d=.2, tall=TALL, **kw):
    """A circle facing us (or its upper part), as round on screen as the wheel."""
    h = r * tall
    n = round(h * (1 - lowest) / .15)
    step = h * (1 - lowest) / n
    for i in range(n):
        foot = lowest * h + i * step
        half = r * math.sqrt(max(0, 1 - ((foot + step / 2) / h) ** 2))
        k.box(mat, x, y, z + foot, 2 * half, d, step, **kw)


def hub_sign(k, y):
    k.box("black", 0, y, CZ + (y - Y) * -1 - .85, 1.8, .2, 1.7, text="12", ink="chalk", letter=2)


def places():
    """Where each car hangs from."""
    return [(x, z + 1.1) for x, z in map(at, ANGLES)]


def roof(k, mat, x, z, y, **kw):
    round_face(k, mat, x, y, z - .4, 1.14, lowest=0, tall=.85, **kw)


def tub(k, mat, x, z, y, **kw):
    k.box(mat, x, y, z - 2.05, 2.36, .2, .6, **kw)


CHICK = ("..YY..", ".YYYY.", "YYOOYY", "YYYYYY", "YYYYYY", ".YYYY.")     # a round chick and its beak, a letter to a pixel
INK = {"Y": "#ffff50", "O": "#ff7a20"}
ROW = math.sqrt(2) / 10      # how much height or depth one row of pixels shows


def chick(k, column, row, y):
    for up, line in enumerate(reversed(CHICK)):
        for i, c in enumerate(line):
            if c != ".":
                k.box("cheese", (column + i + .5) / 10, y, (row + up) * ROW - y, .1, .01, ROW, colour=INK[c], no_shadow=True)


def car(k, x, z):
    roof(k, "cream", x, z, CAR - .1)
    k.box("blue", x, CAR + .2, z - 1.65, 2.1, .1, 1.3, colour="#7bb4e0")
    for side in (-1.1, 1.1):
        k.box("cream", x + side, CAR, z - 1.65, .14, .2, 1.3)
    tub(k, "lightwood", x, z, CAR - .1)
    for seat in (-1, 0, 1):                  # three chicks
        chick(k, round(x * 10) + seat * 7 - 3, math.ceil((z - 1.45 + CAR + .1) / ROW), CAR - .36)


def draw(k):
    for s in (-1, 1):
        k.leaning("lightwood", s * 2.0, 0, 0, CZ, Y + .5, .42, .3)
    for deg in ANGLES:
        x, z = at(deg)
        k.leaning("cream", 0, CZ, x, z, Y + .15, .2, .2)
    ring(k, "cream", R, .38, Y + .05, .2)
    k.box("cream", 0, Y - .05, CZ + TALL * R, .3, .2, .95)          # the knob on top

    round_face(k, "cream", 0, Y - .2, CZ, 1.42)
    hub_sign(k, Y - .4)
    for x, z in places():
        car(k, x, z)

    # the ticket hut
    k.box("lightwood", 0, HUT, 0, 2.9, .9, 2.4)
    k.door(0, HUT)
    for x in (-1.12, 1.12):
        k.window(x, HUT, .8, .36, .9)
    k.awning(0, HUT - .02, 2.95, 2.9, "lightwood", "cream", d=.66)
