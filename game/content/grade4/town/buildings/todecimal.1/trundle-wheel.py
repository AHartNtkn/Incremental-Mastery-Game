"""A trundle wheel for measuring the street, resting before the wall."""


def draw(k):
    k.disc("black", 3.4, -1.34, .55, .55, .14)
    k.disc("white", 3.4, -1.37, .55, .4, .08)
    k.disc("red", 3.4, -1.4, .55, .16, .08)
    k.box("red", 3.4, -1.42, .55, .1, .06, .4)
    k.leaning("red", 3.4, .55, 4.4, .92, -1.34, .2, .1)
    k.box("blue", 4.45, -1.34, .8, .36, .14, .26)
