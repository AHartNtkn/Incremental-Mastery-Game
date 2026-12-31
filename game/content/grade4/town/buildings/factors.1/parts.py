"""The Gem Museum's measures and pieces, shared by the building and its upgrades. Heights are in pixels of the picture."""
import math

UPZ = 10 * math.cos(math.radians(45))        # pixels a unit of height takes


def P(n):
    return n / UPZ


GROUND, CORNICE = 16, 2                      # the ground floor, and the ledge on it
LIP = 2                                      # a roof's front edge
# each case: how many across, rows, width, depth, its foot, its roof's width
CASES = []
_z = GROUND + CORNICE
for cols, rows, w, d, roof in ((12, 1, 7.8, 1.8, 7.9), (6, 2, 4.1, 1.4, 4.4), (4, 3, 2.6, 1.0, 2.66)):
    CASES.append((cols, rows, w, d, _z, roof))
    _z += rows * 8 + 1 + LIP
TOP = _z
WINDOWS = (-3.05, -1.75, 1.75, 3.05)
PILLARS = (-3.72, -2.4, 2.4, 3.72)


def dot(k, x, y, row, colour):
    """One pixel of the picture, x pixels from the middle and row pixels up, on a face at y."""
    k.box("white", (x + .5) / 10, y, P(row) - y, .1, .03, P(1), colour=colour, no_shadow=True)


def places(case):
    """The middle column and foot row of every slot in a case."""
    cols, rows, w, d, z, roof = CASES[case]
    for j in range(rows):
        for i in range(cols):
            yield math.floor((i - (cols - 1) / 2) * (6 if cols == 12 else 7)), z + 1 + 8 * j


def stones(k, case):
    for cx, foot in places(case):
        for row, wide in ((1, 3), (2, 5), (3, 5), (4, 3)):
            for a in range(-(wide // 2), wide // 2 + 1):
                dot(k, cx + a, -.08, foot + row, "#c8c1c8" if row == 4 or a < 0 else "#ac98c4")


def diamonds(k, case):
    for cx, foot in places(case):
        for row, wide in enumerate((1, 3, 5, 5, 3)):          # from the point up
            for a in range(-(wide // 2), wide // 2 + 1):
                colour = "#ffffff" if a < 0 or row == 4 else "#e8ffff" if a == 0 else "#7bb4e0"
                dot(k, cx + a, -.1, foot + row, colour)


def roof(k, case, colour, front=-.15, lift=0):
    cols, rows, w, d, z, rw = CASES[case]
    k.box("white", 0, front, P(z + rows * 8 + 1) + lift, rw, d - front, P(LIP), colour=colour)
