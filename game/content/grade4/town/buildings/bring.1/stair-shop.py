"""The stair wall painted sea green, with a wide peeping window under a purple sunshade."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    for i in range(8):
        a, h = EDGE + W * i, HIGH - (i + 1) * RISE
        x0, x1 = a - (.1 if i else 0), a + W - (.1 if i < 7 else 0)
        k.box("teal", (x0 + x1) / 2, -.03, .65, x1 - x0, .02, h - .72 - .65, no_shadow=True)
    k.box("cream", 1.5, -.14, .75, 2.2, .1, 1.45)
    for x in (.98, 2.02):
        k.box("window", x, -.2, .9, .92, .1, 1.15)
    k.awning(1.5, -.1, 2.55, 2.4, "purple", "cream", .5)
