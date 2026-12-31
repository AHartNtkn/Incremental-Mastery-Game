"""Stop and go lamps at the two ends of the gate's top beam."""


def draw(k):
    for x, mat in ((-1.75, "red"), (1.75, "lightleaf")):
        k.box("black", x, -.2, 7.45, .72, .2, .55)
        k.disc(mat, x, -.28, 7.72, .24, .08)
