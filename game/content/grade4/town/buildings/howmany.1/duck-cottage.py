"""A duck cottage on stilts at the back, where the ducks sleep."""


def draw(k):
    x, y = 3.45, 2.6
    k.box("wood", x, y + .2, 0, .3, .3, 1.6)
    k.box("cream", x, y, 1.5, 1.05, .8, 1.1)
    k.gable("red", x, y - .1, 2.6, 1.1, 1.0, .75)
    k.disc("black", x, y - .05, 2.05, .27, .05)
