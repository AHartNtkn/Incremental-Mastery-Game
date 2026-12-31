"""A big gold star on top of the tallest column."""

ROWS = ("......#......", ".....###.....", ".....###.....", "#############", ".###########.", "...#######...", "...#######...", "..#########..",
        "..####.####..", ".###.....###.")


def draw(k):
    for r, row in enumerate(ROWS):
        z = 9.6 + (len(ROWS) - 1 - r) * .1428
        for c, dot in enumerate(row):
            if dot == "#":
                k.box("yellow", (c - 6) * .1, .5, z, .1, .1, .1428, colour="#ffff60" if 2 < r < 7 and 4 < c < 8 else "#ffe000", no_shadow=True)
