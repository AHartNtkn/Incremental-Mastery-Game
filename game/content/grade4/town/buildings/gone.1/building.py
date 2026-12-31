"""How much was taken away: a little house with a quarter of it rubbed out. The chalk line keeps the shape of the whole,
so what is left and what was taken can be told apart, and the eraser that did it is still on the end of the roof."""
import math

WALL, ROOF, TRIM = "bluechalk", "red", "cream"
HALF, EAVE, PEAK, FLOOR = 3.2, 6.0, 8.5, 3.1
OVER = .35                      # how far the roof reaches past the wall
SLOPE = (PEAK - EAVE) / HALF
LOW = EAVE - SLOPE * OVER       # the roof's lower edge
WHITE = "#ffffff"


def roof_z(x):
    """The roof's middle line, x out from its peak."""
    return PEAK + .1 - (PEAK + .1 - LOW) / (HALF + OVER) * abs(x)


def stroke(k, x, y, z, w, h, d=.2):
    """An upright or level chalk stroke: x its middle, z its foot."""
    k.box("chalk", x, y, z, w, d, h, no_shadow=True, colour=WHITE)


def line(k, x0, z0, x1, z1, y=-.1, thick=.3):
    k.leaning("chalk", x0, z0, x1, z1, y, thick, .4, no_shadow=True, colour=WHITE)


def drawn(k, x, y, z, w, h, t=.14, fill=True):
    """A thing only drawn: a chalk outline, with slate inside it."""
    if fill:
        k.box("slate", x, y + .03, z, w, .1, h, no_shadow=True, colour="#629265")
    for foot in (z, z + h - t):
        stroke(k, x, y, foot, w, t, .12)
    for side in (-1, 1):
        stroke(k, x + side * (w - t) / 2, y, z, t, h, .12)


def draw(k):
    # what is left
    k.box(WALL, 0, 0, 0, 2 * HALF, 3, FLOOR)
    k.box(WALL, -HALF / 2, 0, FLOOR, HALF, 3, EAVE - FLOOR)
    n = math.hypot(SLOPE, 1)
    k.poly(WALL, [((-SLOPE / n, 0, 1 / n), PEAK / n), ((1, 0, 0), 0), ((-1, 0, 0), HALF), ((0, -1, 0), 0), ((0, 1, 0), 3), ((0, 0, -1), -EAVE)],
           (-HALF, 0, EAVE), (0, 3, PEAK))
    k.leaning(ROOF, -HALF - OVER, LOW, 0, PEAK + .1, -.35, .5, 2.9)
    k.leaning(TRIM, -HALF - OVER, LOW - .22, -.05, PEAK - .15, -.42, .24, .1)
    k.box("board", HALF / 2, 0, FLOOR, HALF, 3, .08)                    # where the rooms were: bare slate
    k.box(TRIM, 0, -.14, FLOOR - .18, 2 * HALF + .2, .14, .32)
    for z, w, h in ((3.25, .34, .75), (4.45, .18, .6), (5.55, .42, .5), (6.6, .22, .65), (7.7, .12, .5)):   # the ragged edge
        k.box(WALL, w / 2 - .02, 0, z, w, .5, h)

    # the shape of what was taken
    line(k, 0, PEAK + .1, HALF + OVER, LOW, -.3, .34)
    line(k, HALF - .05, EAVE - .1, HALF - .05, FLOOR)

    # all of the ground floor is there
    k.door(0, 0, mat="navy")
    for x in (-1.95, 1.95):
        k.window(x, 0, .85, 1.1, 1.25)
    k.window(-HALF / 2, 0, 4.15, 1.1, 1.3)

    # the eraser that did it, still on the cut end of the roof
    ux, uz = math.cos(-.55), math.sin(-.55)
    for mat, a, b, y, thick, d, extra in (("pink", 0, 1.3, .6, 1.1, .85, {"colour": "#ffbcb4"}), ("blue", 1.3, 2.25, .57, 1.14, .88, {})):
        k.leaning(mat, -.6 + ux * a, 9.35 + uz * a, -.6 + ux * b, 9.35 + uz * b, y, thick, d, **extra)
