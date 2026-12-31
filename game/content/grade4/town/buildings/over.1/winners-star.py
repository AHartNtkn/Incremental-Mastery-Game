"""A gold star on top of the tallest column."""

ROWS = ("....#....", "...###...", "...###...", "#########", ".#######.", "..#####..", ".#######.", ".###.###.", ".##...##.")


def draw(k):
    for r, row in enumerate(ROWS):
        z = 9.72 + (len(ROWS) - 1 - r) * .1428
        for c, dot in enumerate(row):
            if dot == "#":
                k.box("lamp", (c - 4) * .12, .5, z, .12, .1, .1428, colour="#ffeea2", no_shadow=True)
