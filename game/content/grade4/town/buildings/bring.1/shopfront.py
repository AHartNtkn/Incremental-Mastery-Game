"""The front door gets sea-green walls, a striped porch and two lanterns."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    k.box("teal", -2.6, -.03, .65, 4.8, .02, 2.2, no_shadow=True)
    k.awning(-2.6, 0, 2.8, 2.0, "purple", "cream", .5)
    for side in (-1, 1):
        x = -2.6 + side * .96
        k.box("black", x, -.2, .9, .2, .2, .2)
        k.ball("lamp", x, -.35, 1.35, .25)
