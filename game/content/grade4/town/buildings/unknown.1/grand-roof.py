"""The grand roof: a cream cornice, a red pediment with a gold boss, and the fly tower behind."""


def draw(k):
    k.box("cream", 0, -.35, 6.8, 8.8, .4, .4)
    k.gable("red", 0, -.35, 7.2, 7.0, 1.4, 1.5)
    k.disc("yellow", 0, -.45, 7.8, .55, .2)
    k.disc("lamp", 0, -.5, 7.8, .31, .2)
    k.box("wood", 0, 1.1, 7.15, 3.2, 1.2, 2.15)
    k.windows((-.9, .9), 1.1, 8.5, .7, .65)
    k.box("cream", 0, 1.0, 9.3, 3.5, 1.4, .2)
    k.pyramid("red", 0, 1.0, 9.5, 3.5, 1.4, .9)
    k.ball("yellow", 0, 1.7, 10.55, .32)
