"""A shining brass stand under the jug."""


def draw(k):
    k.box("brass", -1.6, .2, 0, 3.3, .9, .4)
    for x in (-2.95, -1.6, -.25):
        k.box("yellow", x, .15, .06, .4, .05, .24)
