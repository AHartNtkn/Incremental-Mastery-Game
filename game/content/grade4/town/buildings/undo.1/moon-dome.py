"""A round red dome on top of the sum, with a great lamp."""


def draw(k):
    k.disc("red", 0, .5, 8.0, 1.2, .3)
    k.ball("lamp", 0, .3, 8.55, .48, no_shadow=True)
