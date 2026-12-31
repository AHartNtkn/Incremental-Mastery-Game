"""A wooden press with a red screw wheel, for squeezing the next jugful."""


def draw(k):
    x = -3.62
    k.cyl("lightwood", x, -.5, 0, .36, 1.1)
    for z in (.2, .75):
        k.cyl("cream", x, -.5, z, .37, .14)
    k.cyl("metal", x, -.5, 1.1, .11, .65)
    k.box("red", x, -.58, 1.75, .72, .2, .26)
