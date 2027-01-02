"""Two round windows beside the door."""


def draw(k):
    for x in (-3.5, -.65):
        k.disc("cream", x, -.08, 2.2, .5, .1)
        k.disc("window", x, -.13, 2.2, .37, .05)
        k.box("cream", x, -.16, 1.84, .1, .03, .72)
