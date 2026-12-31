"""Equal so far, look right: a little wooden station where two block trains are checked wagon by wagon from the engine
rightwards. The stacks match, match again, and at the third pair they don't: the red lamp. Its upgrades paint it, give it
grand engines and one more pair of wagons, and build its signal tower."""

COLS = (-1.48, .12, 1.72, 3.32)          # the wagons, read from the left
MID = .02
FRONT = (.15, 3.06, (("yellow", 2), ("blue", 1), ("red", 3)))       # y, z of the rail, and each wagon's blocks
BACK = (3.75, 4.66, (("yellow", 2), ("blue", 1), ("red", 1)))


def wagon(k, x, y, z, mat, n):
    for s in (-.38, .38):
        k.disc("black", x + s, y - .02, z + .36, .25, .2)
    k.box("green", x, y, z + .36, 1.3, .8, .42)
    for i in range(n):      # toy blocks, a dark join between one and the next, so they can be counted
        foot = z + .78 + .9 * i
        k.box(mat, x, y + .05, foot, 1.0, .45, .9, colour={"yellow": "#ffd800", "blue": "#4f95e8", "red": "#f0564a"}[mat])
        if i:
            k.box("black", x, y - .01, foot - .07, 1.0, .1, .14)
        k.box("cream", x, y - .02, foot + .3, .3, .1, .3, no_shadow=True)


def draw(k):
    k.box("lightwood", MID, 0, 0, 9.0, 5.2, 3.0)
    k.box("wood", MID, -.06, 2.66, 9.2, 5.3, .4)
    k.door(-3.28, 0, mat="teal")
    k.awning(-3.28, 0, 2.62, 1.9, "darkwood", "darkwood", d=.5)
    k.windows(COLS, 0, .55, 1.0, 1.0)
    for x in COLS:
        k.box("darkwood", x, -.34, .12, 1.3, .3, .34)
    # the upper platform, and the signal on its post behind it
    k.box("lightwood", MID, 3.4, 3.0, 9.0, 1.8, 1.5)
    k.box("wood", MID, 3.34, 4.46, 9.2, 1.9, .2)
    x = COLS[2]
    k.box("metal", x, 5.3, 4.5, .4, .3, 1.7)
    k.disc("black", x, 5.15, 6.9, .9, .4)
    k.disc("cream", x, 5.08, 6.9, .72, .1, no_shadow=True)
    k.disc("red", x, 5.0, 6.9, .52, .1, no_shadow=True, colour="#ff5a45")
    for y, z, loads in (BACK, FRONT):
        k.box("black", MID, y + .25, z, 8.9, .6, .14)                    # the rail
        for c, (mat, n) in zip(COLS, loads):
            wagon(k, c, y, z, mat, n)
        # a little engine at the left, where reading starts
        for s in (-4.0, -3.0):
            k.disc("black", s, y - .02, z + .36, .25, .2)
        k.box("green", -3.45, y, z + .36, 1.6, .8, .5)
        k.box("green", -3.0, y + .05, z + .86, .7, .7, .7)
        k.cyl("black", -3.9, y + .45, z + .86, .2, .7)
    # a lamp under each pair: only the one that stops you is lit
    for x, mat in zip(COLS, ("eraser", "eraser", "red", "eraser")):
        k.disc("black", x, -.12, 2.34, .55, .1)
        k.disc(mat, x, -.22, 2.34, .42, .1, no_shadow=True, colour="#ff5a45" if mat == "red" else "#4c4a5c")
