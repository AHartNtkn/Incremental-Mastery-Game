"""A fat red post box."""


def draw(k):
    k.cyl("red", 3.57, -.9, 0, .39, 1.35)
    k.ball("red", 3.57, -.9, 1.35, .42, .7)
    k.box("black", 3.57, -1.33, 1.0, .44, .06, .14)
    k.box("cream", 3.57, -1.33, .45, .36, .06, .3)
