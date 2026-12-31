"""Value of an expression: a courthouse with an inner room inside an outer one, the innermost settled first."""


def draw(k):
    for i in range(3):
        k.box("chalk", 0, -.9 + i * .35, i * .3, 7.8 - .4 * i, 4.6 - .35 * i, .3)
    k.box("board", 0, 1.4, .9, 6, 2.2, 3.6)
    for x, mat in ((-2.8, "chalk"), (-1.5, "pinkchalk"), (1.5, "pinkchalk"), (2.8, "chalk")):
        k.cyl(mat, x, .6, .9, .42, 3.5)
        k.box("chalk", x, .1, .9, 1.05, 1, .2)
        k.box("chalk", x, .1, 4.2, 1.05, 1, .2)
    k.door(0, 1.4, .9, w=1.5, h=2.4, mat="red")
    k.box("chalk", 0, 0, 4.4, 7.2, 3.8, .45)
    k.gable("board", 0, -.05, 4.85, 7.4, 3.9, 2)
    k.gable("chalk", 0, -.12, 4.95, 6.3, .15, 1.65)
    k.gable("board", 0, -.2, 5.1, 4.6, .15, 1.2)
    k.gable("bluechalk", 0, -.28, 5.2, 2.8, .15, .75)
