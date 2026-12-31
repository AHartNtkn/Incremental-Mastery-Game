"""The back of the case painted deep blue, with little stars."""


def draw(k):
    k.box("navy", 0, 1.42, 2.1, 4.6, .1, 4.0)
    for x, z in ((-2.0, 4.6), (-.8, 4.0), (.8, 4.7), (2.05, 3.9), (-2.1, 3.6), (2.1, 4.9)):
        k.box("cream", x, 1.36, z, .3, .06, .14)
        k.box("cream", x, 1.36, z - .1, .1, .06, .34)
