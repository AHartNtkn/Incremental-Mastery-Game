"""The left tower built over in red blocks, with a cream band and a window."""
X = -2.9


def draw(k):
    k.box("redblock", X, -.03, 0, 2.4, .03, 4.4)
    k.box("cream", X, -.06, 1.7, 2.4, .04, .2)
    k.window(X, -.03, .45, .9, .9)
