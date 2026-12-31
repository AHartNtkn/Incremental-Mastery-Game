"""A golden doorway with a pink shell over it."""


def draw(k):
    for x in (-.8, .8):
        k.box("yellow", x, -.3, 0, .34, .14, 1.85)
    k.box("yellow", 0, -.3, 1.82, 2.0, .14, .38)
    k.disc("pink", 0, -.36, 1.9, .3, .06)
