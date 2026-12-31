"""A giant roll of paper on the front wall, its printed sheet hanging down."""


def draw(k):
    k.box("white", -1.48, -.16, .2, .72, .08, 1.6)
    for z in (.45, .8, 1.15, 1.5):
        k.box("blue", -1.48, -.18, z, .5, .02, .14)
    k.rod("white", -1.48, -.2, 1.82, .2, .72)
    for x in (-1.89, -1.07):
        k.rod("red", x, -.2, 1.82, .24, .1)
