"""A fat hydrant with its hose coiled against it."""


def draw(k):
    red = {"colour": "#ff5a48"}
    k.cyl("red", 4.6, -1.62, 0, .36, 1.05, **red)
    k.ball("red", 4.6, -1.62, 1.05, .34, **red)
    k.rod("brass", 4.6, -1.62, .7, .17, .8)
    k.ball("brass", 4.6, -1.62, 1.42, .14)
    k.disc("card", 4.52, -1.98, .36, .36, .1)
    k.disc("darkwood", 4.52, -2.0, .36, .14, .03)
