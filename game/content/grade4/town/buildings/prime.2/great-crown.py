"""The small crown grows into the great gold one, with a ruby."""


def draw(k):
    k.box("yellow", 0, .3, 8.62, 2.6, 1.0, .65)
    for x, h in ((-1.02, .9), (0, 1.2), (1.02, .9)):
        k.pyramid("yellow", x, .3, 9.27, .66, .7, h)
        k.ball("yellow", x, .65, 9.27 + h, .25)
    k.disc("red", 0, .22, 8.94, .27, .1)
