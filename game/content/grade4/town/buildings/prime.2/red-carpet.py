"""A red carpet with gold edges from the door down the step."""


def draw(k):
    k.box("red", 0, -1.24, 0, 1.9, 1.12, .09)
    for x in (-.82, .82):
        k.box("yellow", x, -1.24, .09, .16, 1.12, .02)
