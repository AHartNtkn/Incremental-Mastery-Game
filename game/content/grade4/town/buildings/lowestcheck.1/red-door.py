"""A barn-red double door with golden knobs."""


def draw(k):
    k.box("red", 0, -.19, 0, 1.2, .12, 1.8)
    k.box("black", 0, -.21, 0, .1, .04, 1.8)
    for x in (-.25, .25):
        k.ball("yellow", x, -.26, .9, .12)
    k.box("cream", 0, -.2, 1.45, 1.2, .04, .12)
