"""A purple runner down the stairs, edged in cream."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    for i in range(8):
        x, h = EDGE + W * (i + .5), HIGH - (i + 1) * RISE
        k.box("purple", x, -.1, h - .25, W, 1.0, .27)
        k.box("cream", x, -.13, h - .4, W, .05, .15)
