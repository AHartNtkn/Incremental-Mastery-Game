"""A striped awning and a golden door."""


def draw(k):
    k.box("yellow", 0, -.19, 0, 1.2, .03, 1.8)
    k.box("brass", 0, -.21, .15, .08, .02, 1.5)
    for x in (-.25, .25):
        k.ball("red", x, -.26, .8, .13)
    k.awning(0, 0, 2.3, 2.0, d=.45)
