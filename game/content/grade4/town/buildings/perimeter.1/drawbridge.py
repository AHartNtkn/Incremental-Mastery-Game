"""Planks from the door across the moat, with a low rail along each side."""


def draw(k):
    k.box("lightwood", 0, -1.95, .06, 1.92, 1.4, .14)
    for x in (-.86, .86):
        k.box("wood", x, -1.95, .06, .2, 1.4, .22)
