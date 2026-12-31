"""A tub in the yard holds three spare balls, ready for the next drawer."""


def draw(k):
    k.cyl("purple", -3.14, -1.15, 0, .8, .7)
    k.cyl("cream", -3.14, -1.15, .4, .83, .18)
    for dx, dy, mat in ((-.42, .05, "red"), (.42, .05, "blue"), (0, -.3, "yellow")):
        k.ball(mat, -3.14 + dx, -1.15 + dy, .82, .38)
