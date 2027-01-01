"""A swirl of cream and a fat cherry on each of the three slices."""

TOP = 3.0


def draw(k):
    for x, y, z in ((-3.5, .45, TOP + 1.06), (-1.0, .4, TOP + 3.07), (1.7, .4, TOP + 3.07)):
        k.ball("pink", x + .87, y + .55, z + .08, .44, .6)
        k.ball("apple", x + .87, y + .5, z + .5, .34)
        k.leaning("leaf", x + .87, z + .75, x + 1.12, z + 1.05, y + .5, .12, .12)
