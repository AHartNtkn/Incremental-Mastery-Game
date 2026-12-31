"""The giant frying pan, with the two eggs sunny side up."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.cyl("metal", 2.45, 1.75, 1.55, 1.52, .42)
    k.cyl("black", 2.45, 1.75, 1.97, 1.34, .04, no_shadow=True)
    k.box("darkwood", 2.45, -.9, 1.72, .42, 1.15, .24)
    for x, y in ((2.1, 2.3), (2.8, 1.15)):
        for dx, dy, r in ((0, 0, .6), (.3, .14, .42), (-.28, -.12, .44)):
            k.cyl("white", x + dx, y + dy, 2.0, r, .06, no_shadow=True)
        k.ball("yellow", x, y, 2.12, .38, .72)
