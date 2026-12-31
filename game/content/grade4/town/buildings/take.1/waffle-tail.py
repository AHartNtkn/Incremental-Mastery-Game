"""The tail gets its criss-cross scales."""


def draw(k):
    for x, z, r in ((-3.1, 3.4, .55), (-3.7, 3.9, .85), (-4.05, 4.7, .9), (-4.1, 5.4, .65)):
        k.disc("chocolate", x, 1.39, z, r, .4, no_shadow=True)
