"""The front of the box painted purple."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.at(0, -.03, .03)   # just in front of the first day's, at the same spot in the picture
    k.box("purple", M, 0, 0, 5.0, 4.1, 2.5)
