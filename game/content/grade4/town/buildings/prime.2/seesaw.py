"""Fair Share Seesaw: 3 sits on each side and it is dead level, because 6 splits."""

LIFE = dict(does="seesaw", at=(1.9, -.9, .9), face="right")


def draw(k):
    x, y = 3.1, -.95
    k.gable("purple", x, y - .05, 0, 1.3, .55, .8)
    k.box("yellow", x, y, .76, 2.7, .45, .24)
    for side in (-1, 1):
        k.box("white", x + side * .5, y + .05, 1.0, .72, .3, 1.15, text="3", ink="navy", letter=1)
        k.box("red", x + side * 1.2, y - .02, 1.0, .3, .5, .16)
