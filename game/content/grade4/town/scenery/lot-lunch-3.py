"""A carton of milk with a straw, and a glass poured."""


def draw(k):
    k.box("white", -1.3, 1.2, 0, 2.2, 2, 3)
    k.box("blue", -1.3, 1.15, .9, 2.2, .1, 1)
    k.gable("white", -1.3, 1.2, 3, 2.2, 2, 1.1, ridge="x")
    k.box("white", -1.3, 2.1, 4, 2.2, .2, .5)
    k.leaning("red", -.8, 3.6, -.2, 5.6, 1.5, .22, .22)
    k.cyl("glass", 1.6, 1.4, 0, .8, 1.9)
    k.cyl("white", 1.6, 1.4, 0, .82, 1.3)
    k.cyl("bread", 3, .6, 0, .7, .3)
    k.cyl("bread", 3.1, .7, .3, .68, .28)
