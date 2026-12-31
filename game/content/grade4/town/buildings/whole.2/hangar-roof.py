"""The shed's great round hangar roof."""
import math


def arch(k, mat, x, y, z, r, d):
    """The upper half of a round, seen end on."""
    planes = [((math.cos(a), 0, math.sin(a)), math.cos(a) * x + math.sin(a) * z + r) for a in (i * math.pi / 10 for i in range(11))]
    k.poly(mat, planes + [((0, 0, -1), -z), ((0, -1, 0), -y), ((0, 1, 0), y + d)], (x - r, y, z), (x + r, y + d, z + r + .1))


def draw(k):
    arch(k, "red", -3.08, -.08, 1.7, .9, 1.7)
    arch(k, "white", -3.08, -.16, 1.7, .68, .1)
    arch(k, "red", -3.08, -.2, 1.7, .5, .1)
    k.disc("window", -3.08, -.24, 2.05, .24, .06)
