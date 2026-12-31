"""Folded Paper Hat: one for the house, folded down its middle, so both sides are the same."""

LIFE = dict(does="fold paper hats", out=True)


def draw(k):
    y, top = -1.0, 7.05

    def row(mat, n, wide):
        """The nth row of pixels from the hat's point, `wide` pixels across."""
        k.box(mat, 0, y, top - .142 * (n + 1), wide * .1, .06, .142, no_shadow=True)

    for n in range(8):
        row("red", n, 2 + 2.6 * n)
    for n in (8, 9):
        row("white", n, 24)
    row("red", 10, 24)
    for n in (1, 3, 5, 7):   # the fold, dashed
        k.box("white", 0, y - .06, top - .142 * (n + 1), .2, .06, .142, no_shadow=True)
