"""A plain town hall with a clock."""


def draw(k):
    k.box("cream", 0, 0, 0, 8.4, 4, 3.6)
    k.gable("red", 0, -.2, 3.6, 9, 4.4, 2, "x")
    k.box("white", 0, -.4, 0, 3, 3, 5.6)
    k.pyramid("red", 0, -.6, 5.6, 3.5, 3.4, 2.4)
    k.disc("white", 0, -.5, 4.6, .8, .1)
    k.box("black", 0, -.56, 4.6, .12, .06, .55)
    k.box("black", .2, -.56, 4.55, .5, .06, .12)
    k.door(0, -.4, w=1.5, h=2)
    k.windows((-3.2, -2.1, 2.1, 3.2), 0, 1.1, .7, 1.2)
