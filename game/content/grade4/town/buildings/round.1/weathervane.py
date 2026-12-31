"""Which-Way Weathervane: up past halfway, so its arrow points on to 40."""
LIFE = dict(does="admire", at=(0, -1.0, 0), face="back")
Y = 2.3


def draw(k):
    k.box("darkwood", 0, Y, 0, .2, .2, 8.0)
    k.ball("brass", 0, Y, 6.9, .28)
    k.box("brass", -.05, Y - .05, 7.7, 1.7, .14, .22)
    for side in (-1, 1):
        k.leaning("red", .65, 7.81 + side * .5, 1.35, 7.81, Y - .1, .3, .14)
    k.box("red", .8, Y - .1, 7.5, .3, .14, .62)
    k.box("green", -.95, Y - .1, 7.45, .45, .14, .75)
    k.ball("brass", 0, Y, 8.25, .24)
