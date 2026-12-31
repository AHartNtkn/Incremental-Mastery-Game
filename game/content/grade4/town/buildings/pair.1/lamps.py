"""A round golden lamp on each side of the door."""


def draw(k):
    for x in (-.8, .82):
        k.box("black", x, -.2, .6, .14, .2, .5)
        k.ball("lamp", x, -.4, 1.15, .31, no_shadow=True)
