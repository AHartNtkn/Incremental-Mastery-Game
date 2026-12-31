"""What the courthouse and its upgrades share: a court front (two columns, their beam and pediment) and a side room's floor."""

ROOMS = 4.15                    # the middle of each side room


def court(k, mat, y, half, col, top, rise, r):
    """Columns at +-half from z .9 to `top`, under a beam and a pediment with a dark heart."""
    for s in (-1, 1):
        k.box(mat, s * half, y - .4, .9, r * 2.5, .8, .22)
        k.cyl(col, s * half, y, .9, r, top - .9)
        k.box(mat, s * half, y - .4, top - .22, r * 2.5, .8, .22)
    w = 2 * half + .6
    k.box(mat, 0, y - .45, top, w, .9, .4)
    k.gable(mat, 0, y - .45, top + .4, w + .2, .5, rise)
    k.gable("board", 0, y - .53, top + .52, w - 1.35, .15, rise - .62)


def window(k, x, y, z, w=.8, h=1.0):
    """A plain chalk-blue pane in a cream frame."""
    k.box("cream", x, y - .06, z - .14, w + .3, .1, h + .28)
    k.box("bluechalk", x, y - .12, z, w, .1, h, colour="#7fc0dc")


def upper(k, s):
    """The upper floor of one side room, under its own little pediment."""
    x = s * ROOMS
    k.box("chalk", x, .7, 2.0, 1.6, 2.4, 2.3)
    k.box("pinkchalk", x, .55, 2.0, 1.7, .2, .25)
    k.box("pinkchalk", x, .55, 4.3, 1.7, 2.7, .35)
    k.gable("chalk", x, .6, 4.65, 1.7, 2.5, 1.35)
    k.gable("bluechalk", x, .52, 4.82, 1.0, .1, .7)
    window(k, x, .7, 2.9)
