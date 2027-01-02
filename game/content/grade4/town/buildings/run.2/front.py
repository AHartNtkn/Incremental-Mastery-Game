"""The front painted sea-green, with two tall windows to watch the lifting through."""


def draw(k):
    def paint(x0, x1, z0, z1):
        k.box("teal", (x0 + x1) / 2, -.02, z0, x1 - x0, .02, z1 - z0)

    paint(-2.24, 2.24, 2.0, 3.0)
    for side in (-1, 1):
        paint(min(side * .9, side * 2.24), max(side * .9, side * 2.24), 0, 2.0)
        k.window(side * 1.58, -.06, .6, 1.0, 1.4)
