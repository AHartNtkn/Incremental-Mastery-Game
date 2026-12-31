"""A deep blue back for every column of X's, so the plot stands out from across town."""

XS = (-3, -1.5, 0, 1.5, 3)
COUNTS = (2, 3, 4, 2, 1)


def draw(k):
    for x, n in zip(XS, COUNTS):
        k.box("navy", x, .82, 5.1, 1.5, .1, n * 1.05, no_shadow=True)
