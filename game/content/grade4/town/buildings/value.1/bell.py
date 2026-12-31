"""The verdict bell in its little chalk tower on the ridge."""


def draw(k):
    for s in (-1, 1):
        k.box("chalk", s * .6, 2.0, 9.2, .28, .5, 1.3)
    k.box("chalk", 0, 1.9, 10.4, 1.7, .7, .25)
    k.gable("pinkchalk", 0, 1.9, 10.65, 1.8, .7, .6)
    k.cone("brass", 0, 2.1, 9.55, .45, .2, .65)
    k.ball("brass", 0, 2.1, 9.45, .15)
