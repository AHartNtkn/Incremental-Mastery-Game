"""A tall red door with a round window in a cream arch."""


def draw(k):
    k.box("cream", 0, -.2, 0, 1.7, .12, 1.7)
    k.box("red", 0, -.3, 0, 1.3, .1, 1.56)
    k.disc("cream", 0, -.36, 1.15, .34, .06)
    k.disc("window", 0, -.4, 1.15, .22, .04)
    k.ball("brass", .42, -.36, .75, .13)
