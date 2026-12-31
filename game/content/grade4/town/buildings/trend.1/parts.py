"""What the chime hall and its upgrades share: where the bells hang, and the shapes of a flowerpot turned upside down."""
import math

XS = (-3.45, -1.15, 1.15, 3.45)   # the four strings, 4, 3, 2 and 1 pots long
COUNTS = (4, 3, 2, 1)
TOP = 7.55                     # the beam's foot
P = 1.3                        # from one pot to the next
FRONT = -1.0                   # the pots' front


def pots():
    for x, n in zip(XS, COUNTS):
        for i in range(n):
            yield x, TOP - (i + 1) * P


def slope(k, mat, x, y, z, w0, w1, h, d, **kw):
    """A front-facing trapezoid, w0 at its foot and w1 at its top."""
    L = math.hypot(h, (w0 - w1) / 2)
    nx, nz = h / L, (w0 - w1) / 2 / L
    k.poly(mat, [((nx, 0, nz), nx * (x + w0 / 2) + nz * z), ((-nx, 0, nz), -nx * (x - w0 / 2) + nz * z), ((0, -.95, .31), -.95 * y + .31 * z),
                 ((0, 1, 0), y + d), ((0, 0, -1), -z), ((0, 0, 1), z + h)], (x - w0 / 2, y, z), (x + w0 / 2, y + d, z + h), **kw)


def half_round(k, mat, x, y, z, r, d, **kw):
    planes = [((math.cos(a), 0, math.sin(a)), math.cos(a) * x + math.sin(a) * z + r) for a in (math.pi * i / 16 for i in range(17))]
    k.poly(mat, planes + [((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), -z)], (x - r, y, z), (x + r, y + d, z + r), **kw)


def frame(k, mat, lift=0):
    """The two posts and the beam the bells hang from."""
    for x in (-4.45, 4.45):
        k.box(mat, x, -.55 - lift, 0, .4, .3, TOP)
    k.box(mat, 0, -.6 - lift, TOP, 9.5, .9, .45, no_shadow=True)


def rim(k, x, z, colour, lift=0):
    k.box("terracotta", x, FRONT - lift, z + lift, 1.45, .1, .26, colour=colour, no_shadow=True)
