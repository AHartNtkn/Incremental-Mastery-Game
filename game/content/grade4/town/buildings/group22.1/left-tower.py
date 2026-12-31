"""The left gate tower: a green upper storey with a window, under a pointed red roof."""


def draw(k):
    x = -1 * 3.0
    k.box("green", x, 0, 3.4, 1.7, 1.2, 3.3)
    k.window(x, 0, 4.45, .9, 1.3)
    k.box("cream", x, -.08, 6.7, 1.8, 1.35, .3)
    k.pyramid("red", x, -.08, 7.0, 1.8, 1.35, 1.1)
