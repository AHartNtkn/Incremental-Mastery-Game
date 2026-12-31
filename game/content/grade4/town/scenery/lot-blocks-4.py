"""A rail of counting beads as tall as a person."""


def draw(k):
    for side in (-1, 1):
        k.box("lightwood", side * 3, 1, 0, .4, .5, 3.6)
    k.box("lightwood", 0, 1, 3.5, 6.8, .5, .35)
    for z, mat, xs in ((2.8, "red", (-2.3, -1.6, -.9, 1.7, 2.4)), (1.9, "yellow", (-2.3, 1, 1.7, 2.4)), (1, "blue", (-2.3, -1.6, -.9, -.2, 2.4))):
        k.rod("metal", 0, 1.2, z, .07, 5.8)
        for x in xs:
            k.ball(mat, x, 1.2, z, .37)
    k.bush(3.6, .5, r=.4)
