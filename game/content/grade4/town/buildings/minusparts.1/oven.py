"""Knobs and an oven door for the cooker."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    for x in (1.75, 3.15):
        k.disc("black", x, -.1, 1.18, .18, .12)
    k.box("metal", 2.45, -.06, .2, 1.8, .08, .62)
    k.box("black", 2.45, -.12, .34, 1.3, .08, .3)
