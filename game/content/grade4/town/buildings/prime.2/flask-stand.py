"""A red velvet cushion with gold tassels under the great flask."""


def draw(k):
    k.box("red", 0, .1, 3.1, 2.5, 1.0, .45)
    for x in (-1.3, 1.3):
        k.ball("yellow", x, .1, 3.22, .24)
