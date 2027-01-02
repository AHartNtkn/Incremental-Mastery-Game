"""Grand red frames round both eyes, and the bridge between them."""


def draw(k):
    z = 5.0
    for x in (-1.9, 1.9):
        k.disc("red", x, .1, z, 1.68, .15)
    k.leaning("red", -.5, z + .42, 0, z + .82, -.1, .4, .12)
    k.leaning("red", .5, z + .42, 0, z + .82, -.1, .4, .12)
