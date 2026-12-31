"""A tall window with green shutters on the left."""


def draw(k):
    x = -1 * 2.2
    k.window(x, -.14, .85, 1.1, 1.15)
    for side in (-1, 1):
        k.box("green", x + side * .9, -.24, .72, .36, .14, 1.42)
