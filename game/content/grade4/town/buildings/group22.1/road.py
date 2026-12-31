"""The road through the gate, with its white lines."""


def draw(k):
    k.box("eraser", 0, -2.0, 0, 3.8, 3.4, .04)
    for x in (-.55, .55):
        k.box("white", x, -1.95, .04, .25, 1.0, .02)
    for x in (-1.7, 1.7):
        k.box("yellow", x, -2.0, .04, .2, 3.4, .02)
