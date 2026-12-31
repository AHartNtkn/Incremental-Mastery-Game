"""A brass handrail all the way down the stairs."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    post = lambda i: (EDGE + W * (i + .5), HIGH - (i + 1) * RISE)
    for i in (0, 4, 7):
        x, h = post(i)
        k.box("purple", x, 1.05, h, .16, .12, 1.0)
        k.ball("brass", x, 1.1, h + 1.05, .14)
    (x0, h0), (x1, h1) = post(0), post(7)
    k.leaning("purple", x0, h0 + 1.0, x1, h1 + 1.0, 1.08, .3, .1)
