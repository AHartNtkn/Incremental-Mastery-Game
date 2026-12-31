"""A wide window with red shutters for the mouse's side of the house."""


def draw(k):
    k.window(2.2, 0, .6, 1.3, 1.05)
    for x in (1.33, 3.07):
        k.box("red", x, -.14, .5, .34, .1, 1.2)
