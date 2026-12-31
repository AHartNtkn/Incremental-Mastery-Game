"""A red lantern on a post at each front corner of the dock."""


def draw(k):
    for s in (-1, 1):
        x = s * 3.68
        k.cyl("navy", x, -1.68, 0, .14, .5)
        k.ball("red", x, -1.68, .82, .31, 1.1)
        k.cyl("brass", x, -1.68, 1.1, .18, .16)
