"""Big head for the take-apart robot."""
C = .4            # a cube, across (4 pixels)
H = 4 / 7         # and up
PX = 1 / 7
TOP = 10 * H      # the top of the hundred
ARM = 1.4         # where the ten-rods start
ARMS = (2.75, 3.2)   # the left edge of each rod of the right arm; the left arm mirrors it
FIST = ARM + 10 * H + .2


def pix(k, mat, x, y, z, rows, colours=None, d=.02):
    """Pixel art on a front face at y: rows of characters, their top row first, centred on x, their foot at z."""
    w = len(rows[0])
    for j, row in enumerate(reversed(rows)):
        for i, c in enumerate(row):
            if c in colours:
                k.box(colours[c], x + (i - w / 2 + .5) * .1, y - d, z + j * PX, .1, d, PX, no_shadow=True)


def rounded(k, mat, x, y, z, w, d, h, top, foot, **kw):
    """A box seen from the front with its corners cut."""
    l, r, c = x - w / 2, x + w / 2, .7071
    k.poly(mat, [((-1, 0, 0), -l), ((1, 0, 0), r), ((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), -z), ((0, 0, 1), z + h),
                 ((-c, 0, c), c * (z + h - l - top)), ((c, 0, c), c * (r + z + h - top)),
                 ((-c, 0, -c), c * (-l - z - foot)), ((c, 0, -c), c * (r - z - foot))],
           (l, y, z), (r, y + d, z + h), **kw)


def hundred(k, mat, join, front):
    """Ten cubes by ten: the chest."""
    rounded(k, mat[0], 0, front, 0, 4.0, H - front, TOP, .4, .2, **mat[1])
    for i in range(1, 10):
        x = -2 + i * C + .05
        cut = .2 if i in (1, 9) else 0
        k.box(join[0], x, front - .02, cut, .1, .02, TOP - cut * 1.5, no_shadow=True, **join[1])
    for j in range(1, 10):
        cut = .25 if j == 9 else 0
        k.box(join[0], 0, front - .03, j * H, 4.0 - 2 * cut, .02, PX, no_shadow=True, **join[1])


def tens(k, mat, join, front):
    """Two rods of ten cubes to each arm."""
    for s in (-1, 1):
        for a in ARMS:
            x = s * (a + C / 2)
            k.box(mat[0], x, front, ARM, C, H, TOP, **mat[1])
            for j in range(1, 10):
                k.box(join[0], x, front - .03, ARM + j * H, C, .02, PX, no_shadow=True, **join[1])


def ones(k, mat, join, front):
    """Four one-cubes, two to a hand."""
    for s in (-1, 1):
        for i, a in enumerate(ARMS):
            k.box(mat[0], s * (a + C / 2), front, FIST, C, H, H, **mat[1])
        k.box(join[0], s * (ARMS[0] + .425), front - .03, FIST, .1, .02, H, no_shadow=True, **join[1])


def plate(k, frame="metal", dy=0):
    """The number on the chest, once."""
    k.box(frame, 0, -.1 + dy, 3.15, 2.9, .1, 2.25 - dy)
    k.box("black", 0, -.16 + dy, 3.5, 2.36, .06, 1.55, text="144", ink="lamp", letter=2)


def door(k, mat, pane, dy=0):
    k.box("cream", 0, -.08 + dy, 0, 1.6, .12, 2.0 - dy)
    k.box(mat, 0, -.16 + dy, 0, 1.2, .12, 1.8 - dy)
    k.box("cream", 0, -.18 + dy, .85, .7, .04, 4 * PX)
    k.box(pane, 0, -.2 + dy, .85 + PX, .5, .04, 2 * PX)


def gear(k, mat, dot, dy=0):
    """The arm's strut from the chest, and the wheel at its end."""
    for s in (-1, 1):
        x = s * 3.35
        k.box(mat, s * 2.7, -.05 + dy, ARM - .5, 1.5, .4, .5 - dy)
        k.disc(mat, x, -.2 + dy, ARM - .5, .5, .2)
        for a, z in ((-.55, 0), (.55, 0), (0, -.75), (-.4, -.55), (.4, -.55), (-.4, .55), (.4, .55)):
            k.box(mat, x + a, -.2 + dy, ARM - .65 + z, .2, .2, 2 * PX)
        k.disc(dot, x, -.24 + dy, ARM - .5, .22, .05)


def boot(k, mat, sole, dy=0, toe=None):
    for s in (-1, 1):
        x = s * 1.4
        rounded(k, mat, x, -.75 + dy, 0, 1.05, .6, 1.35 - dy, .35, 0)
        k.box(mat, x, -1.1 + dy, 0, 1.05, .4, .6 - dy)
        k.box(sole, x, -1.12 + dy, 0, 1.15, .45, .22 - dy)
        if toe:
            k.box(toe, x, -.79 + dy, .85, 1.05, .05, 2 * PX)
            k.box(toe, x, -1.13 + dy, .3, .5, .05, 2 * PX)


def draw(k):
    z = TOP + .45
    rounded(k, "white", 0, -.2, z, 3.4, 1.3, 3.2, .8, .4)
    for s in (-1, 1):
        k.box("metal", s * 1.72, .1, z + .9, .16, .6, 1.1)
        eye = ["...kkkk...", ".kkwwwwkk.", ".kwwwwwwk.", "kwwkkkkwwk", "kwkkWWkkwk", "kwkkWWkkwk", "kwkkkkkkwk", ".kwkkkkwk.", ".kkwwwwkk.", "...kkkk..."]
        pix(k, None, s * .75, -.2, z + 1.35, eye, {"k": "black", "w": "bluechalk", "W": "white"})
        pix(k, None, s * 1.3, -.2, z + .85, ["ppp", "ppp"], {"p": "pink"})
    grin = ["k.............k", "kkkkkkkkkkkkkkk", ".kwwwwwwwwwwwk.", "..kkrrrrrrrkk..", "....kkkkkkk...."]
    pix(k, None, 0, -.2, z + .3, grin, {"k": "black", "w": "white", "r": "red"})
    k.box("black", 0, .3, z + 3.2, .2, .2, .7)
    k.ball("redblock", 0, .3, z + 4.2, .38)
