"""Add one column: a bare wooden depot whose crane lowers the tenth cube into the rod of ten on its roof."""

B = 4.0                        # the roof


def draw(k):
    k.box("lightwood", -.05, 0, 0, 6.8, 2.8, B)
    k.door(-2.0, 0, w=1.2, h=1.8)
    for x in (.45, 2.1):
        k.window(x, 0, .65, 1.1, 1.1)

    # the rod of ten: nine in place, and the slot that waits for the tenth
    for i in range(9):
        k.box("blueblock", -3.05 + .63 * i, .4, B, .54, .7, .85)
        k.box("cream", -2.735 + .63 * i, .45, B, .09, .6, .72)
    k.box("green", 2.88, .25, B, .94, 1.0, .08, colour="#7fb356")
    k.box("navy", 2.88, .4, B + .08, .66, .7, .03)

    # the tenth cube, on its way down
    k.box("green", 2.88, .35, 5.3, .94, .8, .95, colour="#7fdc5a")
    k.box("cream", 2.88, .31, 5.68, .96, .04, .18)
    k.box("black", 2.88, .65, 6.25, .14, .1, 1.15)

    # the crane
    for i in range(8):
        k.block("redblock", 4.1, .5, .9 * i, .72, .72, .9 if i < 7 else 1.0)
    k.box("orange", 1.45, .5, 7.4, 4.6, .4, .45)
    k.box("orange", 4.1, .45, 7.3, .8, .8, .65)
