"""A bright red double door with brass knobs."""


def draw(k):
    k.box("red", 0, -.2, 0, 1.3, .1, 1.7)
    k.box("black", 0, -.22, 0, .08, .05, 1.7, no_shadow=True)
    for x in (-.28, .28):
        k.ball("lamp", x, -.3, .9, .14, no_shadow=True)
