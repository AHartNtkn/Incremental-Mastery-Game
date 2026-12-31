"""The lower walls of the two gate houses painted green, under a cream rail."""


def draw(k):
    for x in (-3.0, 3.0):
        k.box("green", x, -.02, 0, 1.7, .1, 1.95)
        k.box("cream", x, -.03, 1.95, 1.7, .1, .12, no_shadow=True)
    k.door(-3.0, 0, step=False)
    k.window(3.0, 0, .6, 1.0, 1.1)
