"""The tower upstairs painted sea green, with flower boxes brimming under its windows."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    k.box("teal", -2.6, -.03, 2.85, 4.8, .02, HIGH - .72 - 2.85, no_shadow=True)
    for x in (-4.1, -1.1):
        k.box("purple", x, -.35, 3.15, 1.2, .3, .3)
        for i, mat in enumerate(("pink", "cream", "pink")):
            k.ball(mat, x - .36 + i * .36, -.3, 3.55, .23)
