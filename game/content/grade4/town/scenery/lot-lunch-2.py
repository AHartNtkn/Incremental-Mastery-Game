"""A picnic table under a tree."""


def draw(k):
    k.box("lightwood", -.6, 1.3, 1, 3.4, 1.3, .16)
    for y in (.6, 3):
        k.box("lightwood", -.6, y, .5, 3.4, .5, .14)
    for side in (-1, 1):
        k.box("darkwood", -.6 + side * 1.2, .8, 0, .2, 2.4, .5)
        k.box("darkwood", -.6 + side * 1.2, 1.8, 0, .2, .3, 1)
    k.ball("red", -1.4, 1.9, 1.4, .3)
    k.box("white", -.2, 1.7, 1.16, .8, .5, .1)
    k.box("cheese", -.2, 1.75, 1.26, .55, .4, .2)
    k.tree(2.4, 2.8)
    k.bush(-3.2, 1, mat="lightleaf")
