"""Red shutters on both windows."""


def draw(k):
    for x in (-3.6, -1.9):
        for side in (-.69, .69):
            k.box("red", x + side, -.15, .46, .3, .08, 1.38)
