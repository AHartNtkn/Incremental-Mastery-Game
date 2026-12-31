"""A round ginger cat in the lookout window, waiting to be fetched down."""

TOP = 8.3
GINGER = {"colour": "#ff9c38", "no_shadow": True}


def draw(k):
    k.disc("orange", 0, -.66, TOP + 1.0, .74, .16, **GINGER)
    for s in (-1, 1):
        k.box("orange", s * .5, -.66, TOP + 1.48, .42, .12, .32, **GINGER)
        k.box("orange", s * .58, -.66, TOP + 1.8, .2, .12, .14, **GINGER)
        k.box("black", s * .3, -.82, TOP + 1.02, .2, .08, .3, no_shadow=True)
    k.box("white", 0, -.82, TOP + .46, .6, .08, .4, no_shadow=True)
    k.box("pink", 0, -.88, TOP + .76, .2, .08, .16, no_shadow=True)
