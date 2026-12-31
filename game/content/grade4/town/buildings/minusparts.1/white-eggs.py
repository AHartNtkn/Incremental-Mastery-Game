"""The four eggs, snow white."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.at(0, -.03, .03)   # just in front of the first day's, at the same spot in the picture
    for x in COLS[:2]:
        for y in (.95, 2.95):
            k.ball("white", x, y, 2.82 + .72, .66, 1.14)
