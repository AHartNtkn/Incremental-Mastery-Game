"""Rolled-up maps standing in a rack."""


def draw(k):
    k.box("darkwood", 0, 1, 0, 4.6, 2, .5)
    for x, y, h, mat in ((-1.6, 2, 4, "cream"), (-.6, 2.3, 4.7, "white"), (.5, 2, 3.7, "card"), (1.5, 2.2, 4.3, "cream"), (-1, 1.5, 3, "bluechalk"), (1, 1.5, 3.3, "cream")):
        k.cyl(mat, x, y, .5, .36, h)
        k.cyl("red", x, y, .5 + h * .5, .4, .25)
    k.box("darkwood", 0, 1, 1.4, 4.6, .14, .3)
    k.tree(-3.4, 2.6, kind="fir", size=.8)
