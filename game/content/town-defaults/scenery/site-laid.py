"""A building under construction: its floor laid, its frame going up, bricks and planks waiting."""


def draw(k):
    k.box("cream", 0, .3, 0, 6.6, 4.2, .4)
    for x in (-2.9, 0, 2.9):
        for y in (.5, 4):
            k.box("lightwood", x, y, .4, .28, .28, 2.9)
    for y in (.5, 4):
        k.box("lightwood", 0, y, 3.2, 6.2, .28, .28)
    k.leaning("lightwood", -2.8, .5, -.1, 3.2, .5, .22, .2)
    for i in range(3):
        k.box("redblock", 1.6, 1.4, .4 + i * .5, 1.75 - .3 * i, 1.1, .5)
    k.box("wood", -1.4, 2.4, .4, 2, 1.2, .5)
    k.box("yellow", 2.9, -.7, 0, .9, .1, .9)
    k.box("black", 2.9, -.74, .35, .9, .1, .2)
