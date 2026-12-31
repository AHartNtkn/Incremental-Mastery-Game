"""Three pots of paint and a brush."""


def draw(k):
    for x, y, mat in ((-2.2, 1.6, "red"), (0, 2.4, "yellow"), (2.2, 1.6, "blue")):
        k.cyl("white", x, y, 0, .9, 1.5)
        k.cyl(mat, x, y, 1, .94, .4)
        k.cyl("metal", x, y, 1.5, 1, .12)
        k.cyl(mat, x, y, 1.56, .84, .1)
    k.rod("lightwood", -.3, .5, .2, .16, 3)
    k.rod("metal", 1.4, .5, .2, .2, .5)
    k.rod("purple", 1.95, .5, .2, .24, .7)
