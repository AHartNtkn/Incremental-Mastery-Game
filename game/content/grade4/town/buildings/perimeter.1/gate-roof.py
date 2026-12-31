"""A pointed roof on two posts over the door."""


def draw(k):
    for x in (-1.02, 1.02):
        k.box("lightwood", x, -.35, 0, .3, .35, 2.2)
    k.gable("terracotta", 0, -.5, 2.1, 2.5, .5, 1.05)
