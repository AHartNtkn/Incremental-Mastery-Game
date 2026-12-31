"""Is it prime?: a test tube rack house. 11 is tried in tubes 2, 3, 5 and 7, none of them splits it, so it wears the crown."""


def cross(k, x, z, y):
    """The red x of a divisor that did not fit."""
    for side in (-1, 1):
        k.leaning("red", x - .34 * side, z, x + .34 * side, z + .8, y, .24, .1, no_shadow=True)


def draw(k):
    # the rack's foot is the ground floor
    k.box("teal", 0, 0, 0, 5.6, 3.6, 2.95)
    k.box("lightwood", 0, -.1, 2.95, 5.9, 3.8, .28)
    for x in (-2.75, 2.75):
        k.box("lightwood", x, -.08, 0, .34, .2, 2.95)
    k.door(0, 0, mat="red")
    k.windows((-1.95, 2.05), 0, .8, 1.0, 1.1)
    # the rack: two posts, the board, four tubes through it
    for x in (-2.7, 2.7):
        k.box("wood", x, 2.55, 3.23, .3, .7, 1.9)
    k.box("lightwood", 0, 2.25, 4.3, 5.7, 1.2, .95)
    for i, n in enumerate("2357"):
        x, top = -1.98 + i * 1.32, 7.75 + i * .25
        k.cyl("glass", x, 2.85, 3.23, .5, top - 3.23)
        k.cyl("orange", x, 2.85, 3.25, .52, top - 3.9)
        k.cyl("white", x, 2.85, top, .62, .18)
        k.cyl("cocoa", x, 2.85, top + .18, .38, .3)
        k.box("white", x, 2.2, 5.32, .9, .2, 1.65, text=n, ink="black", letter=2)
        cross(k, x, 4.37, 2.12)
    # the glass over the door, with the number none of them splits, and its crown
    k.disc("brass", 0, -.28, 3.02, 1.17, .22)
    k.disc("white", 0, -.34, 3.02, .98, .08)
    k.box("white", 0, -.4, 2.3, 1.5, .08, 1.5, text="11", ink="navy", letter=2, no_shadow=True)
    k.leaning("darkwood", .86, 2.3, 1.45, 1.72, -.3, .3, .16)
    k.box("yellow", 0, -.34, 4.12, 1.1, .2, .3)
    for x, h in ((-.43, .55), (0, .75), (.43, .55)):
        k.pyramid("yellow", x, -.34, 4.42, .34, .2, h)
