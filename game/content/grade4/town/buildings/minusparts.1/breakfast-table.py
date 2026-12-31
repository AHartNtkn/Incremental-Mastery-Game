"""A table with a blue cloth, two boiled eggs in yellow cups and a plate of toast soldiers."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    for x in (1.75, 3.15):
        k.box("darkwood", x, -1.6, 0, .18, .5, .3)
    k.box("blue", 2.45, -1.9, .3, 2.0, .85, .18)
    for x in (1.85, 2.45):
        k.cyl("yellow", x, -1.45, .48, .2, .24)
        k.ball("white", x, -1.45, .94, .23, 1.2)
    k.cyl("white", 3.05, -1.5, .48, .34, .08)
    for dx in (-.16, .14):
        k.box("crust", 3.05 + dx, -1.6, .56, .18, .34, .14)
