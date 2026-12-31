"""Wide golden double doors."""


def draw(k):
    k.box("cream", 0, -.52, 0, 2.1, .1, 1.68)
    k.box("yellow", 0, -.58, 0, 1.85, .1, 1.55, colour="#ffe000")
    k.box("darkwood", 0, -.62, 0, .12, .1, 1.55)
    for x in (-.28, .28):
        k.box("red", x, -.64, .6, .2, .1, .3)
