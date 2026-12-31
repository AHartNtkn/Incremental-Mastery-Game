"""A pyramid of steps to climb and jump off."""


def draw(k):
    for i, (w, mat) in enumerate(((6, "redblock"), (4.4, "yellowblock"), (2.8, "greenblock"), (1.3, "blueblock"))):
        k.block(mat, 0, .3 + i * .55, i * .875, w, 3.6 - i * .75, .875)
    k.flag(0, 2.2, 3.5, "red")
