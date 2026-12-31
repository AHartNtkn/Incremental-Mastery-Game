"""A striped awning over a new chocolate door."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.at(0, -.03, .03)   # just in front of the first day's, at the same spot in the picture
    k.door(M, 0, 0, mat="door", step=False)
    k.awning(M, 0, 2.35, 1.8, "yellow", "white", d=.6)
