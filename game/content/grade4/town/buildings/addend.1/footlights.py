"""A row of footlights along the stage."""


def draw(k):
    for x in (-3.5, -2.1, -.7, .7, 2.1, 3.5):
        k.ball("lamp", x, -.5, 2.62, .3)
