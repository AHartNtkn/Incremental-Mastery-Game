"""A slate roof over the long end of the loft."""


def draw(k):
    k.gable("metal", -2.55, .3, 6.55, 2.2, 1.6, 1.5, ridge="y")
    k.leaning("cream", -3.65, 6.5, -2.55, 7.95, .24, .2, .1)
    k.leaning("cream", -2.55, 7.95, -1.45, 6.5, .24, .2, .1)
    k.disc("navy", -2.55, .2, 7.0, .3, .06)
