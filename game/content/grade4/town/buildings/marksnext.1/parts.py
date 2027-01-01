"""The typewriter's shared pieces, so that the first day and the upgrades fit one another."""
FACE, STEP, PAPER, YELLOW = "#e16052", "#9e3443", "#ffffff", "#fffa50"


def big_key(k, x, y, z):
    k.cyl("metal", x, y, z, .17, .3)
    k.cyl("black", x, y, z + .25, .5, .16)
    k.cyl("cream", x, y, z + .41, .37, .06)


def stripes(k, x, w):
    """Cream lines along the foot and the top of a stretch of the front."""
    k.box("cream", x, -.05, 0, w, .1, .22)
    k.box("cream", x, -.05, 2.38, w, .1, .14)


def paper(k, y, w, foot, top, letter, spread, z, tile_w, tile_h):
    """The sheet with its number: the first digit done and faded, the next one lit yellow."""
    k.box("white", 0, y, foot, w, .2, top - foot, colour=PAPER)
    for x, d, ink, lit in ((-spread, "8", "metal", False), (0, "5", "black", True), (spread, "2", "black", False)):
        mat, c = ("yellow", YELLOW) if lit else ("white", PAPER)
        if lit:
            k.box(mat, x, y - .03, z - .1, tile_w, .03, tile_h + .2, colour=c, no_shadow=True)
        k.box(mat, x, y - .06, z, tile_w - .2, .03, tile_h, text=d, ink=ink, letter=letter, colour=c, no_shadow=True)


def wing(k, s):
    """One side of the wide machine, s -1 for the left and 1 for the right: a room with a window, two more keys and the
    carriage's end with its knob."""
    k.box("red", s * 3.25, 0, 0, .9, 1.0, 2.5, colour=FACE)
    stripes(k, s * 3.25, .9)
    k.window(s * 3.22, 0, .65, .5, 1.15)
    k.awning(s * 3.22, 0, 2.3, .9, "yellow", "white", .45)
    k.box("red", s * 3.25, 1.0, 0, .9, .9, 2.6, colour=STEP)
    k.box("red", s * 3.25, 1.9, 0, .9, .8, 3.3, colour=STEP)
    k.box("red", s * 3.95, 0, 0, .6, 2.7, 3.4, colour=FACE)
    k.box("red", s * 3.5, 2.7, 0, 1.4, 1.3, 4.5, colour=FACE)
    big_key(k, s * 3.0, 1.25, 2.6)
    big_key(k, s * 2.4, 2.25, 3.3)
    k.rod("black", s * 3.15, 3.0, 5.1, .55, .7)
    k.rod("metal", s * 3.75, 3.0, 5.1, .42, .5)
    k.rod("black", s * 4.25, 3.0, 5.1, .7, .5)
