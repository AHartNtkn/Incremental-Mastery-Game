"""Remembering Easel: on the floor where the room was, a painting of the house as it used to be, whole."""
LIFE = dict(does="paint", at=(.55, 1.0, 3.16), face="right")


def draw(k):
    x, y = 1.65, 1.35
    for side in (-.55, .55):
        k.leaning("darkwood", x + side, 3.16, x + side * .5, 4.6, y, .18, .18)
    k.box("darkwood", x, y - .2, 3.78, 1.75, .25, .16)
    k.box("white", x, y - .14, 3.94, 1.55, .12, 1.3)
    k.box("bluechalk", x, y - .2, 4.05, .9, .08, .55)
    k.gable("red", x, y - .2, 4.6, 1.2, .08, .48)
    k.box("navy", x, y - .26, 4.05, .22, .08, .35)
