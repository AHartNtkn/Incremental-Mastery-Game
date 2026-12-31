"""A teal wooden stage across the front, with room in the middle for the carpet."""


def draw(k):
    for s in (-1, 1):
        k.box("lightwood", s * 2.45, -1.9, 0, 3.0, 1.9, .2, colour="#54a89f")
        k.box("cream", s * 2.45, -1.94, .06, 3.0, .06, .14)
