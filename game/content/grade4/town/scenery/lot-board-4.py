"""A ledge of chalk, with a stick for each color."""


def draw(k):
    k.box("wood", 0, 1, 0, 6.6, 1.6, .7)
    k.box("wood", 0, 2.5, .7, 6.6, .2, .5)
    for x, mat, w in ((-2.2, "chalk", 1.7), (-.3, "pinkchalk", 1.4), (1.4, "bluechalk", 1.3)):
        k.rod(mat, x, 1.6, 1, .3, w)
    k.box("eraser", 2.7, 1.3, .7, 1, .7, .5)
    k.bush(-3.3, .5, r=.45)
