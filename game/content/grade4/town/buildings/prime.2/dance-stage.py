"""One teal stage across the front, wrapping round the doorstep."""


def draw(k):
    for x, d, w in ((-2.45, 1.9, 3.0), (0, .45, 1.9), (2.45, 1.9, 3.0)):
        k.box("teal", x, -1.9, 0, w, d, .2, colour="#54a89f")
    k.box("cream", 0, -1.94, .04, 7.9, .06, .16)
