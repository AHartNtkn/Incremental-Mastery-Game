"""Open a whole into parts: a chocolate bar house, its wrapper torn open, the bar snapping into equal squares to join the loose
ones on the plate next door."""
import math

W, MID = 5.2, -1.3   # the bar's width and middle


def square(k, x, z, turn=0.0, w=1.6):
    """One square of chocolate, standing, with its raised face."""
    k.turned("darkwood", x, 1.15, z, w, 1.1, 1.66, turn)
    k.turned("wood", x, .5, z + .34, w - .7, .24, .98, turn)


def tipped(k, x, z, lean):
    """The same square, tipping over to the right about its middle."""
    for mat, half, y, thick in (("darkwood", .77, .6, 1.1), ("wood", .46, .42, .24)):
        dx, dz = half * math.cos(lean), -half * math.sin(lean)
        k.leaning(mat, x - dx, z - dz, x + dx, z + dz, y, 2 * half + (.06 if mat == "darkwood" else .04), thick)


def loose(k, x, y, z, turn):
    """One square lying flat: the same piece, its raised face up."""
    k.turned("darkwood", x, y, z, 1.0, 1.0, .45, turn)
    k.turned("wood", x, y, z + .45, .56, .56, .18, turn)


def shape(k, mat, pts, y, d):
    """A flat piece of wrapper cut to the corners (x, z) given in order, d thick, its face at y."""
    cx, cz = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        nx, nz = bz - az, ax - bx
        L = math.hypot(nx, nz)
        nx, nz = nx / L, nz / L
        if nx * (cx - ax) + nz * (cz - az) > 0:
            nx, nz = -nx, -nz
        planes.append(((nx, 0, nz), nx * ax + nz * az))
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + d, max(zs)))


def peel(k, edge, side):
    """One side of the wrapper, torn and bent outward: blue paper with its foil lining showing."""
    at = lambda pts: [(edge + side * x, z) for x, z in pts]
    shape(k, "blue", at([(-1.0, 3.7), (0, 3.7), (.6, 5.1), (.62, 6.3), (.1, 5.6)]), .05, .45)
    shape(k, "metal", at([(-.8, 3.9), (-.15, 3.9), (.33, 5.05), (.4, 5.7), (.1, 5.25)]), -.05, .2)


def draw(k):
    # the wrapper round the foot of the bar, with its label
    k.box("blue", MID, 0, 0, W, 2.6, 3.7)
    k.box("cream", MID, -.04, 2.25, W + .04, 2.68, .9)
    k.box("red", MID, -.08, 2.55, W + .08, 2.76, .25)
    k.door(MID, -.04, w=1.3, h=1.8, mat="red")
    k.windows((MID - 1.7, MID + 1.7), 0, .7, .8, 1)
    # the foil, torn in teeth, and the wrapper's two sides peeled back
    k.box("metal", MID, -.05, 3.7, W, 2.7, .3)
    for i in range(7):
        k.gable("metal", MID - W / 2 + (i + .5) * W / 7, -.08, 3.95, W / 7, .3, .8 if i % 2 else .45)
    peel(k, MID - W / 2, -1)
    peel(k, MID + W / 2, 1)
    # the bar: two rows still whole, the top one snapping apart, its last square tipping over to the plate
    k.box("chocolate", MID, .75, 3.9, W - .5, .9, 3.3)
    for row in (0, 1):
        for i in (-1, 0, 1):
            square(k, MID + i * 1.64, 4.05 + row * 1.7)
    tipped(k, MID - 1.8, 8.38, -.17)
    square(k, MID, 7.45, w=1.45)
    tipped(k, MID + 2.15, 8.55, .55)
    # a bird come for the crumbs, on the left flap
    x = MID - W / 2 - .15
    k.ball("yellow", x, .2, 6.18, .42)
    k.box("orange", x - .36, .15, 6.22, .26, .2, .16)   # its tail
    k.ball("yellow", x + .22, .1, 6.68, .31)
    k.box("orange", x + .55, -.05, 6.55, .32, .2, .2)
    k.box("black", x + .3, -.22, 6.74, .12, .12, .12)
    # the plate counter beside it, with the loose squares already there
    k.box("teal", 2.9, .3, 0, 2.7, 2.6, 2.3)
    k.box("cream", 2.9, .26, 1.8, 2.74, 2.68, .18)
    k.window(2.9, .3, .55, 1.3, .9)
    k.cyl("white", 2.9, 1.6, 2.3, 1.45, .2)
    loose(k, 2.3, 2.25, 2.5, .12)
    loose(k, 3.55, 1.75, 2.5, -.15)
    loose(k, 2.45, .8, 2.5, -.08)
