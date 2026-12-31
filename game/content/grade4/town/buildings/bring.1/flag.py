"""A tall red delivery flag at the back of the tower."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    x, y = -2.9, 2.2
    k.box("black", x, y, HIGH + .3, .14, .14, 2.3)
    k.box("teal", x + .65, y, HIGH + 1.75, 1.2, .1, .75)
    k.ball("brass", x, y, HIGH + 2.55, .18)
