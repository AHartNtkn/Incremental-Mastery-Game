"""A thermometer as tall as a tree."""


def draw(k):
    k.box("white", 0, 1.4, 0, 1.7, .5, 5.2)
    k.box("yellow", 0, 1.35, 5.2, 1.9, .6, .3)
    k.box("red", 0, 1.26, .8, .3, .12, 2.7)
    k.ball("red", 0, 1.3, .75, .45)
    k.box("metal", 0, 1.3, 3.5, .3, .08, 1.2)
    for i in range(7):
        k.box("black", .55, 1.34, 1.4 + i * .5, .4 if i % 2 else .6, .08, .1)
    k.cyl("lightwood", 0, 1.6, 0, 1.2, .3)
    k.tree(-2.8, 2.6, kind="fir", size=.9)
    k.tree(2.7, 2.8, kind="tall", size=.9)
