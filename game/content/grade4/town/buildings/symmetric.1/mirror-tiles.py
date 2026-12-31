"""Mirror Tiles: a floor of painted squares, each one matched by its partner across the fold, to hop on."""

LIFE = dict(does="hopscotch", at=(-2.35, -.75, 0), face="front")

# the left half of each row, from the outside in; the right half is its mirror image
ROWS = (("teal", "yellow"), ("pink", "teal"), ("yellow", "pink"))


def draw(k):
    x = -2.35
    for j, row in enumerate(ROWS):
        for i, mat in enumerate(row + row[::-1]):
            k.box(mat, x + (i - 1.5) * .41, -1.18 + .38 * j, 0, .41, .38, .1, no_shadow=True)
    for i in range(4):   # the fold, dashed
        k.box("purple", x, -1.2 + .32 * i, .1, .12, .2, .05, no_shadow=True)
