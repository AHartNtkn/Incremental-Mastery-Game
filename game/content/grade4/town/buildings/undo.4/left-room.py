"""The left front room: cream paint, red shutters, pink flowers."""


def draw(k):
    for s, x0, x1 in ((-1, -3.4, -1.15),):
        k.box("cream", (x0 + x1) / 2, -.04, 0, x1 - x0, .04, 1.95)
        x = s * 2.15
        k.window(x, -.06, .65, .9, .95)
        for side in (-.74, .74):
            k.box("red", x + side, -.18, .6, .34, .1, 1.1)
        k.box("wood", x, -.45, .28, 1.2, .35, .28)
        for i in range(4):
            k.ball("pink" if i % 2 else "lightleaf", x - .45 + .3 * i, -.45, .66, .19)
