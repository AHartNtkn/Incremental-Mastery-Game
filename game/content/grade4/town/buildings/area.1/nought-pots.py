"""An empty pot in each place the first row leaves over: its noughts."""

C = 1.3


def draw(k):
    for x in (1.5 * C, 2.5 * C):
        k.cone("terracotta", x, .42, 3.06, .3, .44, .5)
        k.cyl("terracotta", x, .42, 3.5, .52, .18)
        k.cyl("soil", x, .42, 3.68, .37, .02)
