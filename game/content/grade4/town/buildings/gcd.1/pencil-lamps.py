"""Two little pencils beside the door, each with a lamp on its point."""


def draw(k):
    for x in (-1.45, 1.45):
        k.pencil(x, -.2, 0, 1.8, "blue" if x > 0 else "yellow", r=.22)
        k.ball("lamp", x, -.2, 2.0, .34)
