"""A striped porch over the door, and two lamps beside it."""


def draw(k):
    k.awning(0, -.02, 2.38, 1.9, a="yellow", b="white", d=.55)
    for x in (-.86, .86):
        k.box("white", x, -.26, 0, .2, .12, 1.85)
        k.ball("red", x, -.4, 1.9, .14)
