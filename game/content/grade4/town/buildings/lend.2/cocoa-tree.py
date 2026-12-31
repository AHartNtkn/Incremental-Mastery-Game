"""Cocoa Pod Tree: the tree the chocolate comes from, its ripe pods growing straight from the trunk."""

LIFE = dict(does="pick", at=(-4.0, 1.4, 0), face="back")


def draw(k):
    k.cyl("wood", -4.32, 2.4, 0, .28, 3.3)
    for x, y, z, r in ((-3.98, 2.6, 3.7, .7), (-3.75, 2.6, 4.7, .95), (-3.2, 2.5, 3.9, .72), (-4.04, 2.5, 5.3, .65), (-3.35, 2.6, 5.0, .6)):
        k.ball("leaf", x, y, z, r)
    for x, y, z, r in ((-3.85, 1.9, 5.15, .5), (-3.2, 1.9, 4.55, .45), (-4.15, 1.85, 4.15, .45), (-3.5, 2.0, 5.45, .36)):
        k.ball("lightleaf", x, y, z, r)
    for x, y, z, mat in ((-4.3, 2.0, 2.6, "orange"), (-4.4, 2.05, 1.7, "yellow"), (-3.3, 1.5, 3.75, "orange"), (-3.85, 1.35, 4.55, "yellow")):
        k.ball(mat, x, y, z, .28, 1.6)
    # two picked ones, waiting at its foot
    k.ball("orange", -4.4, 1.75, .26, .26, .9)
    k.ball("yellow", -4.05, 1.55, .24, .24, .9)
