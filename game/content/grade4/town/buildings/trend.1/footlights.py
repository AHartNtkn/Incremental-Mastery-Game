"""A row of glowing footlights."""


def draw(k):
    for i in range(7):
        k.ball("lamp", -2.7 + i * .9, -1.76, .2, .23)
