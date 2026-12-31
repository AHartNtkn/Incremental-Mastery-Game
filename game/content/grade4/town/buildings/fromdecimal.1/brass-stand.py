"""A shining brass stand under the jug."""


def draw(k):
    k.box("brass", -1.3, .2, 0, 3.0, .9, .4)
    for x in (-2.5, -1.3, -.1):
        k.box("yellow", x, .15, .06, .4, .05, .24)
