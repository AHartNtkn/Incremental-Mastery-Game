"""A window with red shutters in the middle of one square upstairs, where the bathers change."""


def draw(k):
    k.window(-1.59, .46, 5.6, .76, .8)
    for s in (-1, 1):
        k.box("red", -1.59 + s * .6, .36, 5.46, .18, .12, 1.08)
