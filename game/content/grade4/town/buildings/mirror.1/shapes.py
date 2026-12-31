"""What the crab baths and their upgrades share: the crab's tiles (the right half laid to mirror the left) and the sizes."""

LEFT = [".XX....",
        "X......",
        "X..X.E.",
        "XXXX.X.",
        ".XX.XXX",
        "..XXXXX",
        ".XXXXXX",
        "..X..X."]
ROWS = [l + l[-2::-1] for l in LEFT]
TW, TH, Z0 = .6, .857, 2.55
TOP = Z0 + len(ROWS) * TH
HALF = 13 * TW / 2
LAST = ((0, 10), (0, 11))     # the tip of the right claw, still on the hoist
EDGE = TOP - 4 * TH           # the sea's surface
LIFT = 1.1                    # how far above its place the last piece still hangs
POLE = 4.35
WINDOWS = (-3.0, -1.75, 1.75, 3.0)
CLAWS = lambda r, c: r <= 4 and (c <= 3 or c >= 9)
SHELL = lambda r, c: not CLAWS(r, c)


def left(c):
    return -HALF + c * TW


def tile(k, x, z, face, grout, y):
    """A square tile: its grout, and its glazed face set in it. x is its middle, z its foot."""
    k.box("red", x, y + .02, z, TW, .1, TH, colour=grout, no_shadow=True)
    k.box("red", x - .05, y, z + .14, TW - .1, .05, TH - .14, colour=face, no_shadow=True)


def crab(k, part, face, grout, y):
    """The crab's tiles that part(row, column) takes, those in place and those on the hoist. Its eyes are left alone."""
    for r, row in enumerate(ROWS):
        for c, ch in enumerate(row):
            if ch == "X" and part(r, c):
                if (r, c) in LAST:
                    tile(k, left(c) + TW / 2, TOP - (r + 1) * TH + LIFT, face, grout, y)
                else:
                    tile(k, left(c) + TW / 2, TOP - (r + 1) * TH, face, grout, y)
