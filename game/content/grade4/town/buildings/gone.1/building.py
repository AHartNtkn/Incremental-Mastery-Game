"""How much was taken away: a house with a corner rubbed out. The chalk dashes keep the shape of the whole, so what is
gone can be told from what was there and what is left; the eraser that did it is still on the roof."""

COLS, TOP, LOW = (-3.15, -1.15, 1.15, 3.15), 7.6, 3.2


def dashes(k, x0, z0, x1, z1, thick=.3, dash=.55, gap=.35, y=0):
    """A dashed chalk line, level or upright."""
    flat = abs(z1 - z0) < 1e-6
    length = (x1 - x0) if flat else (z1 - z0)
    n = max(1, round((length + gap) / (dash + gap)))
    d = (length - gap * (n - 1)) / n
    for i in range(n):
        a = i * (d + gap)
        if flat:
            k.box("chalk", x0 + a + d / 2, y, z0 - thick / 2, d, thick, thick)
        else:
            k.box("chalk", x0, y, z0 + a, thick, thick, d)


def draw(k):
    # what is left: a tall half and a low half
    k.box("bluechalk", -2.15, 0, 0, 4.3, 3, TOP)
    k.box("bluechalk", 2.15, 0, 0, 4.3, 3, LOW)
    k.box("lightwood", -2.15, -.2, TOP, 4.6, 3.4, .45)
    k.box("lightwood", 2.25, -.2, LOW, 4.5, 3.4, .35)
    k.box("black", 2.15, .15, LOW + .35, 4.1, 2.7, .08, colour="#2f4a45")     # the blank slate the rubbing left
    k.door(COLS[1], 0, mat="red")
    for x in (COLS[0], COLS[2], COLS[3]):
        k.window(x, 0, .9, 1, 1.25)
    for z in (3.6, 5.6):
        for x in COLS[:2]:
            k.window(x, 0, z, 1, 1.25)
    # what was taken, in dashes: the walls, the roof and every window that stood there
    dashes(k, .35, TOP + .3, 4.45, TOP + .3)
    dashes(k, 4.3, LOW + .7, 4.3, TOP - .1)
    dashes(k, .55, TOP + .3, 4.45, TOP + .3, y=2.8)
    for y in (.6, 1.45, 2.3):
        k.box("chalk", 4.3, y, TOP + .15, .3, .5, .3)
    # the windows as they were, only drawn now
    for z in (3.7, 5.7):
        for x in (1.35, 3.15):
            for h in (z - .1, z + 1.15):              # an empty chalk frame: the window that was here
                k.box("chalk", x, 0, h, 1.3, .2, .25)
            for side in (-.5, .5):
                k.box("chalk", x + side, 0, z, .3, .2, 1.2)
    # the rubbed edge of the tall half, still ragged
    for x, y, w, h in ((.2, 0, .4, .9), (.55, 0, .3, .35), (.2, 1.5, .4, .7)):
        k.box("bluechalk", x, y, LOW + .35, w, .8, h)
    # the eraser, resting where it started
    k.turned("eraser", -1.9, 1.4, TOP + .45, 2.9, 1.5, .6, .25)
    k.turned("lightwood", -1.9, 1.4, TOP + 1.05, 2.9, 1.5, .55, .25)
    # its dust
    for x, y, z, r in ((.1, .3, TOP + .65, .3), (-.3, 0, TOP + .55, .2), (.2, 1.2, TOP + .9, .22)):
        k.ball("chalk", x, y, z, r)
    for x, y, r in ((3.4, -.45, .34), (3.85, -.3, .24), (2.95, -.6, .2), (4.15, -.7, .14)):
        k.ball("chalk", x, y, r * .6, r)
    k.rod("pinkchalk", 1.9, -.75, .18, .18, 1.1)               # the chalk that drew round what was there
