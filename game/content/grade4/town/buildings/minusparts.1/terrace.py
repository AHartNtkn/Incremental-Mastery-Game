"""A yellow and white checked terrace along the front."""
M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    def tiles():
        for i in range(10):
            for j in range(3):
                k.box("yellow" if (i + j) % 2 else "white", M - 2.25 + .5 * i, -1.85 + .5 * j, 0, .5, .5, .15)
    k.on_ground(tiles)
