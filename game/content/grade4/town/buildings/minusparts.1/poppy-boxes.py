"""Yellow window boxes full of poppies."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.at(0, -.03, .03)   # just in front of the first day's, at the same spot in the picture
    for x in WINDOWS:
        k.box("yellow", x, -.35, .25, 1.36, .3, .42)
        for dx in (-.4, 0, .4):
            k.ball("lightleaf", x + dx, -.3, .76, .23)
            k.ball("red", x + dx, -.45, .98, .19)
