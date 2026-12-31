"""Paintbrush Seesaw: a long red plank on a folded wedge, the same length each side of the middle."""

LIFE = dict(does="seesaw", at=(3.35, -.65, .45), face="right")


def draw(k):
    x = 3.86
    k.gable("teal", x, -1.0, 0, .8, .7, .72)
    k.leaning("red", x - .72, .3, x + .72, 1.18, -.85, .22, .4)
    for side, z in ((-1, .3), (1, 1.18)):
        k.box("yellow", x + side * .6, -.85, z + .02, .28, .4, .12)
        a = x + side * .32
        k.box("darkwood", a, -.72, .75 + side * .2, .12, .12, .5)
        k.box("darkwood", a, -.8, 1.22 + side * .2, .28, .3, .12)
