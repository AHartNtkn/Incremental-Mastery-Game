"""A round window on each side of the door."""


def draw(k):
    for x in (-1.24, 1.24):
        k.disc("cream", x, -.1, 1.12, .37, .1)
        k.disc("window", x, -.16, 1.12, .26, .06)
