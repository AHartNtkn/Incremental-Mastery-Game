"""Where things stand in the hatchery, shared so that the paint fits round what it must not cover, like a jigsaw."""
import math

BOXES = (-2.7, 2.7)     # the middles of the two egg boxes
WINDOWS = (-2.65, 2.65)
EAVES = 2.5             # the walls end here; the roof's edge is above
ARCH_R, ARCH_Z = .9, 1.05
FRAME = (1.22, .5, 2.15)  # half width, foot and top of a window with its shutters and hood


def arch(k, mat, y, r=ARCH_R, z=ARCH_Z, d=.06):
    k.box(mat, 0, y, 0, 2 * r, d, z)
    k.disc(mat, 0, y, z, r, d)


def wall_above(x):
    """The heights of the front wall left to paint in the column at x."""
    holes = []
    if abs(x) < ARCH_R:
        holes.append((0, ARCH_Z + math.sqrt(ARCH_R ** 2 - x * x)))
    if any(abs(x - w) < FRAME[0] for w in WINDOWS):
        holes.append((FRAME[1], FRAME[2]))
    z = 0
    for a, b in holes:
        if a > z:
            yield z, a
        z = max(z, b)
    if z < EAVES:
        yield z, EAVES
