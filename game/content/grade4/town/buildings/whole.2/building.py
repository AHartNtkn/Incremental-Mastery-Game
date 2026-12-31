"""Subtract inside an expression: a sky delivery depot. A big red helicopter lifts a whole 3 by 2 pack of crates off the
stack on the roof, all in one go, and leaves a hole just that shape. Its upgrades give it a hangar and a control tower."""

CW, CH = .82, .76                     # a crate
ROOF = 2.2
STACK = [(c, ROOF + r * CH) for c in range(5) for r in range(3) if not (r and 1 <= c <= 3)]
LIFT = ROOF + 3 * CH + .35
LOAD = [(c, LIFT + r * CH) for c in (1, 2, 3) for r in (0, 1)]
TOP = LIFT + 2 * CH
# The helicopter is set far back, so that it is seen high above its load while staying low enough to be wide.
Y, Z = 3.3, 6.2                       # the middle of its cabin
NOSE, BACK, R = -1.25, .4, .95        # the cabin: a round nose, a short body, this thick


def crates(k, mat, proud=0.0):
    for c, z in STACK + LOAD:
        x = (c - 2) * CW
        k.box(mat, x, .11 - proud, z + .11, CW - .2, .05, CH - .2)
        k.box(mat, x, .22 - proud, z + CH, CW - .2, .22, .02 + proud)


def helicopter(k):
    q = dict(no_shadow=True)
    for x in (-1.15, .15):
        k.box("metal", x, Y - .2, Z - 1.4, .2, .2, .8, **q)
    k.rod("metal", -.4, Y - .2, Z - 1.35, .13, 3.0, **q)
    k.ball("red", NOSE, Y, Z, R, **q)
    k.rod("red", (NOSE + BACK) / 2, Y, Z, R, BACK - NOSE, **q)
    k.ball("red", BACK, Y, Z, R, **q)
    k.rod("red", 1.75, Y, Z + .3, .36, 1.6, **q)
    k.rod("red", 2.85, Y, Z + .35, .24, 1.0, **q)
    k.leaning("red", 3.05, Z + .25, 3.55, Z + 1.45, Y - .3, .5, .3, **q)
    k.ball("window", NOSE - .3, Y - .72, Z + .02, .66, **q)        # the big glass nose
    k.box("window", .15, Y - 1.05, Z - .1, .62, .12, .62, **q)     # and the side door's window
    k.cyl("metal", -.4, Y, Z + .85, .2, .7, **q)
    k.box("white", -.35, Y - .2, Z + 1.52, 5.8, .3, .2, **q)
    k.ball("black", -.4, Y - .25, Z + 1.66, .24, **q)


def draw(k):
    # the depot, bare
    k.box("white", 0, 0, 0, 4.4, 1.2, ROOF - .25)
    k.box("black", 0, -.12, ROOF - .25, 4.55, 1.32, .25)
    k.door(0, 0, 0, h=1.6)
    k.windows((-1.45, 1.45), 0, .6, .7, .8)
    # the low shed, one day a hangar, and the stump of the control tower
    k.box("metal", -3.1, 0, 0, 1.7, 1.6, 1.7)
    k.box("darkwood", -3.1, -.04, 0, .8, .04, 1.1)
    k.box("black", -3.1, -.04, 1.55, 1.74, 1.66, .15)
    k.cyl("white", 3.15, .7, 0, .6, 1.7)
    k.cyl("metal", 3.15, .7, 1.7, .68, .2)
    k.box("window", 3.15, .02, .6, .5, .1, .7)
    # the stack on the roof, and the pack lifted out of its middle
    for c, z in STACK + LOAD:
        k.box("darkwood", (c - 2) * CW, .15, z, CW, .35, CH)
    crates(k, "card")
    k.box("black", 0, .2, LIFT - .1, 3 * CW + .1, .3, .1, no_shadow=True)
    # two plain dark ropes, from the pack's corners to the helicopter's belly
    hang = Z - 1.35 + Y - .2 - .1     # the skid's height up the picture, at the ropes' depth
    for s in (-1, 1):
        k.leaning("black", s * 1.15, TOP - .05, s * .7, hang, .08, .2, .08, no_shadow=True)
    helicopter(k)
