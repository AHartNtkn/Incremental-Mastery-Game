"""Two bottles of glue and a stick of it."""


def draw(k):
    for x, y, s in ((-2, 1.8, 1), (.2, 2.3, 1.25)):
        k.cyl("white", x, y, 0, .95 * s, 2.3 * s)
        k.cone("white", x, y, 2.3 * s, .95 * s, .35 * s, .6 * s)
        k.cone("orange", x, y, 2.9 * s, .4 * s, .12 * s, 1 * s)
        k.cyl("blue", x, y, .8 * s, .98 * s, .8 * s)
    k.cyl("yellow", 2.4, 1.4, 0, .65, 1.6)
    k.cyl("white", 2.4, 1.4, 1.6, .55, .5)
    k.cyl("orange", 3.6, .8, 0, .68, .7)
