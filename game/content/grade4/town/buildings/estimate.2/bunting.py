"""A scalloped red and white frill along both booths."""


def draw(k):
    for side in (-1, 1):
        for i in range(5):
            x = side * (1.7 + i * .4)
            mat = "white" if i % 2 else "red"
            k.box(mat, x, .14, 2.66, .4, .08, .28, no_shadow=True)
            k.disc(mat, x, .14, 2.66, .19, .08, no_shadow=True)
