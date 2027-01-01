"""Divide both by the common divisor: a pencil sawmill. Two great pencils lie on the mill's deck, six long and eight long,
with a dark seam at every unit, and each long saw goes through both at once, into twos: three pieces over four."""
import math

H, R = 3.3, .68                 # the deck's underside, and a pencil's radius
FRONT, BACK = 1.3, 4.0         # where the two pencils lie
UNIT, CUT = .8, .7              # a unit of pencil, and the saw's cut
RUBBER, POINT = .55, .75        # the ends, which are not counted
X0 = -(RUBBER + 8 * UNIT + 3 * CUT + POINT) / 2
TOP = H + .25                   # the deck's floor
EAVE = H                        # the walls go up to the deck
HALF = 2.5                      # half the first day's cabin


def left(i):
    """Where the i'th piece of two units begins."""
    return X0 + RUBBER + i * (2 * UNIT + CUT)


CUTS = [left(i) - CUT / 2 for i in (1, 2, 3)]


def pencil(k, y, pieces):
    z = TOP + R
    k.rod("pink", X0 + .17, y, z, R, .34)
    k.rod("metal", X0 + .445, y, z, R * 1.05, .21)
    for i in range(pieces):
        a = left(i)
        k.rod("yellow", a + UNIT, y, z, R, 2 * UNIT)
        k.rod("crust", a + UNIT, y, z, R * 1.02, .12)          # the seam between its two units
    end = left(pieces - 1) + 2 * UNIT
    if pieces < 4:   # the last saw goes through this pencil too: it takes the point off
        end += CUT
    for j, (r, mat) in enumerate(((.6, "bread"), (.45, "bread"), (.3, "bread"), (.15, "black"))):
        k.rod(mat, end + (j + .5) * POINT / 4, y, z, r, POINT / 4)


def tooth(k, mat, a, b, c, y, d):
    """A flat triangle seen from the front, its corners going round anticlockwise."""
    planes = []
    for (x0, z0), (x1, z1) in ((a, b), (b, c), (c, a)):
        L = math.hypot(z1 - z0, x1 - x0)
        n = ((z1 - z0) / L, 0, (x0 - x1) / L)
        planes.append((n, n[0] * x0 + n[2] * z0))
    xs, zs = [p[0] for p in (a, b, c)], [p[1] for p in (a, b, c)]
    k.poly(mat, planes + [((0, -1, 0), -y), ((0, 1, 0), y + d)], (min(xs), y, min(zs)), (max(xs), y + d, max(zs)))


def draw(k):
    # a small plank cabin, and two posts that hold up the ends of the long deck
    k.box("lightwood", 0, 0, 0, 2 * HALF, 4.6, H)
    for x in (-4.65, 4.65):
        for y in (.15, 4.4):
            k.box("darkwood", x, y, 0, .35, .35, H)
    k.box("cream", 0, -.05, H, 9.9, 5.1, .25)
    k.door(0, 0, w=1.2, h=1.8, mat="door")
    k.windows((-1.55, 1.55), 0, .8, .8, 1.0)
    pencil(k, BACK, 3)
    pencil(k, FRONT, 4)
    # three thin saws, each through both pencils at once
    for x in CUTS:
        k.box("metal", x, .5, TOP + 1.65, .2, 3.6, .12)
        k.box("red", x, .3, TOP + 1.55, .34, .3, .3)
