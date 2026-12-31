"""A little square window with a red sill high up at each end of the house."""


def draw(k):
    for s in (-1, 1):
        k.window(s * 5.18, 0, 2.2, .55, .7)
        k.box("red", s * 5.18, -.2, 2.05, .68, .16, .14)
