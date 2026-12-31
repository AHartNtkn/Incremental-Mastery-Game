"""A footing of red bricks along the front, either side of the door."""


def draw(k):
    for s in (-1, 1):
        k.box("redblock", s * 2.11, -.1, 0, 2.0, .14, .4)
