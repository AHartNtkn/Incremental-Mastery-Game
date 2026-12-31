"""The egg tray painted: lilac, with purple cups."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.at(0, -.03, .03)   # just in front of the first day's, at the same spot in the picture
    k.box("purple", M, .12, 2.4, 5.0, 3.98, .22, colour="#a98fd0")
    for x in (M - .825, M + .825):
        k.box("purple", x, .12, 2.62, .12, 3.9, .22)
    for x in COLS:
        for y in (.95, 2.95):
            k.cyl("purple", x, y, 2.62, .74, .2)
            k.cyl("black", x, y, 2.82, .56, .03, no_shadow=True, colour="#4a2f6e")
