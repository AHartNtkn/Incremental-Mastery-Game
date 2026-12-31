"""Undo subtracting: the bowling alley. The ball knocked a pin down; its rope is putting it back, so there will be as many as at the start."""
import math

ROOF, BEAM = 3.04, 7.75     # the top of the roof, and the foot of the beam the ropes run from
EDGE = 2.2                  # the first day's house reaches this far each way; the wings go on from there
SEAM = 2.08                 # and what is added to the first day stops here, so that a wing's corner post covers the join


def stripes(t):
    return 1.5 <= t <= 1.74 or 1.94 <= t <= 2.18


def pin(k, x, y, z):
    k.ball("white", x, y, z + .75, .62, 1.25)
    k.cyl("white", x, y, z + 1.2, .29, 1.1)
    k.cyl("red", x, y, z + 1.5, .33, .24)
    k.cyl("red", x, y, z + 1.94, .33, .24)
    k.ball("white", x, y, z + 2.45, .45)


def rising(k, x, y, z, lean=.45):
    """A pin on its way back: swung over to the left on its rope, above the chalk ring where it belongs."""
    s, c = math.sin(lean), math.cos(lean)

    def at(t):
        return x - (t - 1.2) * s, z + .2 + 1.2 + (t - 1.2) * c

    for i in range(64):
        t = .1 + i * .042
        belly = .62 * math.sqrt(max(0, 1 - ((t - .75) / .775) ** 2))
        head = math.sqrt(max(0, .45 ** 2 - (t - 2.45) ** 2))
        r = max(belly, head, .29 if 1.2 <= t <= 2.4 else 0)
        a, h = at(t)
        if r > .1:
            k.ball("red" if stripes(t) else "white", a, y, h, r + (.04 if stripes(t) else 0))
    a, h = at(2.7)
    foot, n = h - .1, 0
    while foot < 7.98:       # a twisted cord, knotted round the pin's head
        tall = .22 if foot + .22 < 7.98 else BEAM + .55 - foot
        k.box("lamp" if n % 2 else "orange", a, y - .5, foot, .24, .2, tall, no_shadow=True)
        foot, n = foot + .22, n + 1
    k.ball("orange", a, y - .5, h, .22, no_shadow=True)


def ring(k, x):
    k.cyl("chalk", x, 1.2, ROOF + .03, .66, .05)
    k.cyl("eraser", x, 1.2, ROOF + .03, .44, .07)


def beam(k, x0, x1, mat="wood"):
    k.box(mat, (x0 + x1) / 2, 1.3, BEAM, x1 - x0, .499, .649)


def lamps(k, xs):
    for x in xs:
        k.ball("lamp", x, 1.2, BEAM + .32, .17, no_shadow=True)


def draw(k):
    k.box("cream", 0, 0, 0, 2 * EDGE, 3.0, 2.7)
    k.box("eraser", 0, 0, 2.7, 2 * EDGE, 3.0, ROOF - 2.7)
    k.door(0, 0)
    k.windows((-1.65, 1.65), 0, .75, .5, .9)
    for x in (-1.96, 1.96):
        k.box("teal", x, 1.4, ROOF, .24, .3, BEAM - ROOF)
    beam(k, -SEAM, SEAM)
    pin(k, -1.4, 1.2, ROOF)
    pin(k, 0, 1.2, ROOF)
    ring(k, 1.4)
    rising(k, 1.4, 1.2, ROOF + .95)
