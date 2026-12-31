"""Pencil stubs planted in a row, like bollards."""


def draw(k):
    for i, (h, mat) in enumerate(((2, "yellow"), (2.6, "red"), (1.8, "blue"), (2.9, "green"), (2.2, "orange"))):
        k.pencil(-2.8 + 1.4 * i, 1.2 + .8 * (i % 2), 0, h, mat, .45)
    k.tree(-1, 4.4, kind="tall", size=.85)
    k.tree(2.2, 4.2, kind="fir", size=.85)
