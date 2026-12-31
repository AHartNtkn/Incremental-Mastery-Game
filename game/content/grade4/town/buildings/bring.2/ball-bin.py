"""Leftover Ball Bin: the balls that would not share out evenly go out to play."""

LIFE = dict(does="ball", out=True)


def draw(k):
    x, y = -2.7, -1.0
    k.box("blue", x, y, 0, 1.15, .75, .7)
    k.box("cream", x, y - .04, .45, 1.2, .8, .14)
    for dx, dz, mat, r in ((-.3, 0, "red", .34), (.3, 0, "yellow", .34), (0, .35, "green", .3)):
        k.ball(mat, x + dx, y + .35, .85 + dz, r)
