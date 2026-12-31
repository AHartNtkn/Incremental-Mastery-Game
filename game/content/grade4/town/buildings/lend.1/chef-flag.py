"""A green, white and red flag flying beside the house."""


def draw(k):
    k.box("darkwood", 3.36, .5, 0, .14, .14, 5.5)
    for i, mat in enumerate(("green", "white", "red")):
        k.box(mat, 3.5 + i * .19, .5, 3.7 - .08 * i, .2, .1, 1.7, no_shadow=True)
    k.ball("yellow", 3.36, .5, 5.6, .17, no_shadow=True)
