"""The hall: the teacher's desk, with a globe, an apple and the bell that starts the day."""


def draw(k):
    k.at(0, -1.2)
    for side in (-1, 1):
        k.box("wood", side * 4.5, 0, 0, 3.6, 4.8, 4.4)
        for j in range(3):
            k.box("lightwood", side * 4.5, -.12, .35 + j * 1.35, 3, .2, 1.12)
            if j < 2:
                k.box("brass", side * 4.5, -.3, .6 + j * 1.35, .7, .2, .2)
        k.windows((side * 4.5 - .75, side * 4.5 + .75), -.14, 3.18, .7, .75)
    k.box("darkwood", 0, 1.2, 0, 5.4, 3.6, 4.4)
    k.box("wood", 0, .4, 3.1, 5.4, 1, 1.3)
    k.box("board", 0, .3, 3.3, 3.6, .12, .9)
    k.door(0, 1.18, w=2.2, h=2.5, step=False)
    k.box("lightwood", 0, -.5, 4.4, 13.6, 5.9, .5)
    k.at(0, -1.2, 4.9)
    # the globe
    k.box("darkwood", -3.9, 1.6, 0, 2, 2, .3)
    k.cyl("brass", -3.9, 2.5, .3, .25, .5)
    k.ball("globe", -3.9, 2.5, 2.35, 1.7)
    k.cyl("brass", -3.9, 2.5, 4, .12, .5)
    # the apple
    k.ball("apple", .1, 2.3, 1.25, 1.4, .92)
    k.cyl("darkwood", .1, 2.3, 2.3, .12, .8)
    k.turned("lightleaf", .65, 2.3, 2.8, 1, .5, .15, .4)
    # the bell
    k.cyl("darkwood", 4, 2.4, 0, 1.95, .35)
    k.ball("brass", 4, 2.4, .4, 1.75, .85)
    k.ball("red", 4, 2.4, 2.1, .36, .6)
    # a note and a pencil
    k.box("white", -1.6, .2, 0, 1.3, 1, .12)
    k.pencil_lying(1.7, .3, 0, 1.9, r=.14)
