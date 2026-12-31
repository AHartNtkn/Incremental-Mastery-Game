"""Henrietta, sitting in her nest on the lid."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    x, y, z = M, 4.3, 5.25
    k.ball("white", x, y + .15, z + .95, .95, .85)
    for s in (-1, 1):
        k.ball("white", x + s * .8, y + .15, z + .9, .45, 1.1)
    k.ball("white", x, y - .35, z + 1.85, .6)
    for dx, h, r in ((-.24, 2.48, .2), (.04, 2.58, .25), (.3, 2.48, .17)):
        k.ball("red", x + dx, y - .35, z + h, r)
    for s in (-1, 1):
        k.box("black", x + s * .26, y - 1.02, z + 1.92, .18, .1, .22)
    k.box("orange", x, y - 1.06, z + 1.62, .34, .2, .24)
    k.ball("red", x, y - .98, z + 1.42, .15, 1.2)
