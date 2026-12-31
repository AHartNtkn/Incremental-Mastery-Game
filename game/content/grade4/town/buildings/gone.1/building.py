"""How much was taken away: a tall town house with a quarter of it rubbed out. A clean chalk outline keeps the shape of the
whole, so what is gone can be told from what is left, and the eraser that did it is still where the room used to be."""
import math

WALL, ROOF = "bluechalk", "red"
EAVE, PEAK, HALF = 6.0, 8.4, 3.1          # the roof: where it starts, where it points, how far out it reaches


def roof_z(x):
    return PEAK - (PEAK - EAVE) * abs(x) / HALF


def chalk(k, x0, z0, x1, z1, y=0, thick=.3, dash=.75, gap=.22):
    """A chalk line in long dashes."""
    length = math.hypot(x1 - x0, z1 - z0)
    n = max(1, round((length + gap) / (dash + gap)))
    d = (length - gap * (n - 1)) / n
    for i in range(n):
        a, b = i * (d + gap) / length, (i * (d + gap) + d) / length
        k.leaning("chalk", x0 + (x1 - x0) * a, z0 + (z1 - z0) * a, x0 + (x1 - x0) * b, z0 + (z1 - z0) * b, y, thick, .3, no_shadow=True)


def draw(k):
    # what is left: the whole ground floor, and the left half above it
    k.box(WALL, 0, 0, 0, 5.6, 3, 3.1)
    k.box(WALL, -1.4, 0, 3.1, 2.8, 3, EAVE - 3.1)
    slope = (PEAK - EAVE) / HALF
    n = math.hypot(slope, 1)
    k.poly(WALL, [((-slope / n, 0, 1 / n), PEAK / n), ((1, 0, 0), 0), ((-1, 0, 0), 2.8), ((0, -1, 0), 0), ((0, 1, 0), 3), ((0, 0, -1), -EAVE)],
           (-2.8, 0, EAVE), (0, 3, PEAK))
    k.leaning(ROOF, -3.15, EAVE - .02, 0, PEAK + .12, -.3, .42, 3.6)
    k.box("cream", -1.4, -.08, 2.92, 2.9, .1, .26)
    k.box("lightwood", 1.4, 0, 3.1, 2.8, 3, .06)                      # the floor that is left where the rooms were
    k.box("cream", 1.4, -.08, 2.92, 2.9, .1, .26)
    k.door(0, 0, mat="blue")
    k.window(-1.85, 0, .8, 1, 1.2)
    k.window(1.85, 0, .8, 1, 1.2)
    k.window(-1.4, 0, 3.9, 1, 1.35)
    # where the eraser stopped: the wall's broken edge
    for y, z, w, h in ((0, 3.2, .5, .7), (0, 4.5, .25, .6), (0, 5.6, .4, .45), (0, 6.9, .2, .5)):
        k.box(WALL, w / 2 - .02, y, z, w, .6, h)
    # what was taken, as it stood
    chalk(k, 0, PEAK + .12, HALF + .05, EAVE, -.1)
    chalk(k, .1, PEAK + .12, HALF + .15, EAVE, 3.1)                  # the back of the roof that was
    for i in range(3):
        k.box("chalk", HALF + .05, .35 + i * 1.0, EAVE - .15, .3, .7, .3, no_shadow=True)
    chalk(k, HALF + .05, EAVE, 2.66, EAVE, -.1)
    chalk(k, 2.66, 3.3, 2.66, EAVE + .2, -.1)
    # the board eraser, still tipped to its work, and its crumbs
    k.leaning("yellow", 1.62, 3.75, .72, 4.75, .1, .42, .65)
    k.leaning("black", 1.3, 3.45, .4, 4.45, .05, .36, .7)
    for x, y, r in ((.2, .9, .22), (.45, 1.45, .15), (2.25, .0, .14), (2.5, .2, .1)):
        k.ball("chalk", x, y, 3.16 + r * .6, r)
