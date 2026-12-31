"""The grand roof: a cream cornice, a red pediment with a gold boss, and the fly tower behind."""


def draw(k):
    k.box("cream", 0, -.35, 6.8, 8.8, .4, .4)
    k.gable("red", 0, -.35, 7.2, 7.0, 1.6, 1.7)
    k.disc("yellow", 0, -.45, 7.9, .6, .2)
    k.disc("lamp", 0, -.5, 7.9, .34, .2)
    k.box("wood", 0, 1.7, 7.15, 3.4, 1.6, 2.5)
    k.windows((-.9, .9), 1.7, 8.35, .7, .9)
    k.box("cream", 0, 1.6, 9.65, 3.8, 1.8, .25)
    k.pyramid("red", 0, 1.6, 9.9, 3.8, 1.8, 1.2)
    k.ball("yellow", 0, 2.4, 11.2, .4)
