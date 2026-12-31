"""Yellow shutters on both windows."""


def draw(k):
    for x in (-4.55, -1.15):
        for side in (-.62, .62):
            k.box("yellow", x + side, -.12, .55, .25, .1, 1.3)
