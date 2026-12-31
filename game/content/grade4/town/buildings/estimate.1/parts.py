"""Measures and pieces that the magic theatre's drawings share."""
RED, DEEP, GOLD, NIGHT, LIGHT = "#d9483f", "#9e3443", "#f9cc69", "#4d2b73", "#ffeea2"


def house(k, mat, z, h, **kw):
    """A skin on the house's front."""
    k.box(mat, 0, -.02, z, 8.0, .02, h, **kw)


def ledge(k, mat, proud=0, **kw):
    k.box(mat, 0, -.15 - proud, 2.55, 8.0, .15, .35, **kw)


def shutters(k, mat, proud=0, **kw):
    for x in (-2.6, 2.6):
        for side in (-.83, .83):
            k.box(mat, x + side, -.1 - proud, .56, .35, .1, 1.38, **kw)


def lanterns(k, mat, proud=0, **kw):
    for x in (-1.15, 1.15):
        k.ball(mat, x, -.2 - proud, 1.55, .23, no_shadow=True, **kw)
        k.box("black", x, -.14, .95, .12, .1, .45)


def roof(k, mat, proud=0, **kw):
    k.box(mat, 0, -proud, 6.7, 8.0, 2.6 + proud, .6 + proud, **kw)


def wing(k, side):
    """A plain square wing with a flat top, a window and a tall gold diamond."""
    x = side * 4.48
    k.box("purple", x, -.2, 0, .96, 2.4, 6.3)
    k.box("brass", x, -.26, 6.05, .96, .1, .25)
    k.window(x, -.2, .7, .55, 1.3)
    for w, h in ((.22, 1.3), (.42, .8), (.6, .34)):
        k.box("yellow", x, -.26, 4.3 - h / 2, w, .06, h, colour=GOLD)
