"""A big window upstairs, with red shutters, where the bathers change."""


def draw(k):
    k.window(0, .48, 4.3, .72, .85)
    for s in (-1, 1):
        k.box("red", s * .57, .36, 4.16, .22, .12, 1.12)
