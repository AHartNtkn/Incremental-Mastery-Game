"""Two wide box-office windows under striped awnings."""


def draw(k):
    for x in (-2.9, 2.9):
        k.window(x, -.04, .25, 1.5, .95)
        k.awning(x, -.04, 1.75, 1.8, d=.36)
