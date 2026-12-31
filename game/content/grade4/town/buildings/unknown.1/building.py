"""Find the missing number: a theatre whose stage is a blackboard, with the number everyone came to see left out."""


def draw(k):
    k.box("wood", 0, 0, 0, 9, 2.6, 6.6)
    k.box("board", 0, -.12, 2.5, 8.1, .2, 3.6, text="6x?=42", ink="chalk")
    k.box("lightwood", 0, -.6, 2.05, 9, .7, .3)
    k.box("chalk", -2.6, -.5, 2.35, 1, .25, .22)
    k.box("pinkchalk", -1.2, -.45, 2.35, .7, .25, .22)
    k.box("eraser", 2.6, -.55, 2.35, 1.3, .5, .4)
    k.door(0, 0, w=2.2, h=1.75, mat="red")
    k.windows((-3, 3), 0, .5, .9, .95)
    k.box("lightwood", 0, -.15, 6.6, 9.3, 2.9, .4)
    k.gable("red", 0, 0, 7, 5, 2.4, 1.3)
    for x in (-3.9, -3.1, 3.1, 3.9):
        k.ball("lamp", x, .2, 7.2, .26)
