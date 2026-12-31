"""A pointed slate roof over the homecoming door, with a red flag."""


def draw(k):
    k.gable("metal", 2.3, .3, 6.55, 1.8, 1.6, 1.5, ridge="y")
    k.leaning("cream", 1.4, 6.5, 2.3, 7.95, .24, .2, .1)
    k.leaning("cream", 2.3, 7.95, 3.2, 6.5, .24, .2, .1)
    k.box("black", 2.3, .5, 7.8, .12, .12, .9)
    k.box("red", 2.75, .5, 7.95, .8, .08, .6)
