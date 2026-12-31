"""Bouncy Ball Bucket: right of the door, three balls ready to be taken out and played with."""

LIFE = dict(does="ball", out=True)


def draw(k):
    x, y = 1.14, -.5
    k.cone("metal", x, y, 0, .33, .45, .55)
    k.cyl("white", x, y, .53, .48, .08)
    for a, b, z, mat in ((-.18, .05, .78, "red"), (.2, .12, .74, "blue"), (.02, -.14, .98, "yellow")):
        k.ball(mat, x + a, y + b, z, .25)
