"""The bottom drawer stands open, holding the same three."""


def draw(k):
    z = 3.05
    k.box("black", 0, -.26, z - .05, 3.3, .05, 1.0)
    k.box("darkwood", 0, -.9, z, 3.1, .7, .2)
    for side in (-1, 1):
        k.box("lightwood", side * 1.55, -.9, z, .2, .7, .8)
    for i, mat in enumerate(("red", "yellow", "blue")):
        k.ball(mat, (i - 1) * .94, -.48, z + .78, .43)
    k.box("cream", 0, -1.08, z, 3.2, .2, .8)
    k.box("brass", 0, -1.24, z + .28, .9, .18, .24)
