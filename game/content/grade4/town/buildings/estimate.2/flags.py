"""Two tall flags, one on each corner."""


def draw(k):
    for side in (-1, 1):
        k.box("metal", side * 3.38, .5, 3.1, .14, .12, 2.7)
        k.box("red", side * 3.68, .5, 4.95, .5, .08, .75)
        k.box("yellow", side * 3.62, .47, 5.2, .26, .04, .25, colour="#ffff70")
        k.ball("brass", side * 3.38, .5, 5.85, .2)
