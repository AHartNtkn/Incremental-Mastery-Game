"""Cream edges along the box and along the lid."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.at(0, -.03, .03)   # just in front of the first day's, at the same spot in the picture
    k.box("cream", M, -.08, 2.4, 5.1, .2, .22)
    k.box("cream", M, 4.02, 5.05, 5.1, .5, .25)
