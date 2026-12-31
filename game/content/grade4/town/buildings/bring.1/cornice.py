"""A purple crown round the top of the tower."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    k.box("purple", -2.6, -.16, HIGH - .35, 4.8, .2, .65)
    k.box("cream", -2.6, -.2, HIGH + .2, 4.8, .3, .18)
    k.box("cream", -2.6, -.2, HIGH - .45, 4.8, .1, .14)
