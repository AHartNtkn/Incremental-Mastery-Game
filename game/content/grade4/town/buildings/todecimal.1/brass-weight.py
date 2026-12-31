"""The pointer's brass weight, hanging on its ring."""

Z = 2.2 + 6 * .8 + .2


def draw(k):
    k.box("red", 2.05, -.82, Z - .02, .55, .25, .4)
    k.box("black", 2.05, -.78, Z - .2, .14, .1, .2)
    k.cyl("brass", 2.05, -.72, Z - .95, .5, .7)
    k.cyl("brass", 2.05, -.72, Z - .28, .2, .12)
