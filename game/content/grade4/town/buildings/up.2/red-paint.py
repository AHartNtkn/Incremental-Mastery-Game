"""A coat of red paint all round the doors, and a striped canopy over the way in."""


def draw(k):
    for x, w in ((-3.1, .2), (-1.05, .5), (1.05, .5), (3.1, .2)):
        k.box("redblock", x, -.05, 0, w, .05, 2.2)
    for x in (-2.15, 2.15):
        k.box("redblock", x, -.05, 2.1, 1.7, .05, .1)
    k.box("redblock", 0, -.05, 2.0, 1.6, .05, .2)
    k.awning(0, 0, 2.18, 2.5, "yellow", "white", d=.6)
