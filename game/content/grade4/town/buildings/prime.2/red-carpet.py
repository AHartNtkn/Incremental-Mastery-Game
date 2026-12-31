"""A red carpet with gold edges from the door to the street."""


def draw(k):
    k.box("red", 0, -1.98, 0, 1.9, 1.86, .09)
    for x in (-.82, .82):
        k.box("yellow", x, -1.98, .09, .16, 1.86, .02)
