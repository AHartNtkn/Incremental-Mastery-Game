"""Two windows with green shutters."""


def draw(k):
    for x in (-1.4, 1.4):
        k.window(x, 0, .65, .55, .8)
        for s in (-1, 1):
            k.box("green", x + s * .48, -.14, .6, .22, .08, .95)
