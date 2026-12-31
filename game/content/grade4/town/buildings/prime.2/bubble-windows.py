"""A round window each side of the door."""


def draw(k):
    for x in (-1.42, 1.42):
        k.disc("cream", x, -.1, 1.45, .48, .1)
        k.disc("white", x, -.16, 1.45, .34, .08, colour="#7bb4e0")
        k.disc("white", x - .1, -.18, 1.56, .11, .03)
