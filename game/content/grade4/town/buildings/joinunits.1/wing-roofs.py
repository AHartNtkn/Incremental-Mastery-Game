"""Blue slate roofs on both garages."""


def draw(k):
    for s in (-1, 1):
        k.gable("navy", s * 3.1, 0, 3.55, 3.0, 2.6, .95, ridge="x")
        k.box("blue", s * 3.1, 1.2, 4.4, 3.1, .2, .14)
