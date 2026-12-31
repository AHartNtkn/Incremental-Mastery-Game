"""The clock shop's measures and the shapes its upgrades share: a house like a cuckoo clock, its roof, and two cogs of exactly
8 and 12 teeth, each with half a heart where they mesh."""
import math

HALF, WALL, PEAK, OVER = 4.1, 5.6, 10.1, .5      # half the house's width, the eaves' height, the ridge, the roof's overhang
PITCH = 1.12                                     # the length of one tooth and its gap, the same on both cogs
MESH, AXLE = -.7, 4.85                          # where the cogs meet, and the height of their middles
SLOPE = (PEAK - WALL) / HALF
DOOR = 7.95                                      # the middle of the cuckoo's door
SMALL, BIG = 8, 12


def radius(teeth):
    return teeth * PITCH / (2 * math.pi)


def along(side, t):
    """A point of one roof slope, from its eave (t=0) to the ridge (t=1)."""
    x0, z0 = side * (HALF + OVER), WALL - OVER * SLOPE + .25
    return x0 * (1 - t), z0 + (PEAK + .1 - z0) * t


def cog(k, teeth, mat, y=-.5, **look):
    """One wheel facing us. The small one has a tooth toward the mesh; the big one a gap there, so they interlock."""
    r = radius(teeth)
    cx, first = (MESH - r - .06, 0) if teeth == SMALL else (MESH + r + .06, 180 + 180 / teeth)
    k.disc(mat, cx, y, AXLE, r - .36, .4, **look)
    for i in range(teeth):
        a = math.radians(first + i * 360 / teeth)
        c, s = math.cos(a), math.sin(a)
        for start, end, wide in ((r - .45, r + .1, .6), (r, r + .4, .4)):   # each tooth narrows to its tip
            k.leaning(mat, cx + c * start, AXLE + s * start, cx + c * end, AXLE + s * end, y - .02, wide, .4, **look)
    side = 1 if teeth == SMALL else -1           # holes on the half away from the heart
    for turn in ((110, 180, 250) if side == 1 else (-65, 0, 65)):
        b = math.radians(turn)
        k.disc("navy", cx + math.cos(b) * r * .5, y - .05, AXLE + math.sin(b) * r * .5, r * .16, .1, no_shadow=True)
    k.disc("cream", cx, y - .15, AXLE, .24, .08, no_shadow=True) if teeth == BIG else None
    half_heart(k, side, y - .12)


def half_heart(k, side, y):
    """side 1: the left half, on the small wheel; -1: the right half, on the big one. The flat edges face each other."""
    rows = ("0110", "1111", "1111", "0111", "0011", "0001")
    for j, row in enumerate(rows):
        for i, dot in enumerate(row):
            if dot == "1":
                x = MESH - side * (.1 + (3 - i) * .22 + .11)
                k.box("red", x, y, AXLE + (2 - j) * .28 - .14, .22, .06, .28, no_shadow=True, colour="#ff7a68")
