"""A blue walk with white arrows, from the street to the door."""


def draw(k):
    k.box("blue", 0, -1.95, 0, 1.3, 1.0, .04)
    for y in (-1.8, -1.35):
        for i, w in enumerate((.7, .42, .14)):
            k.box("white", 0, y + i * .11, 0, w, .12, .06)
