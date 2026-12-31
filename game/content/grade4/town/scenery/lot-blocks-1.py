"""Blocks left where someone was building."""


def draw(k):
    for x, y, z, mat in ((-2, 1.6, 0, "redblock"), (-.2, 1.6, 0, "yellowblock"), (-1.1, 1.75, 1.75, "blueblock"), (2.2, .5, 0, "greenblock")):
        k.box(mat, x, y, z, 1.75, 1.75, 1.75)
    k.turned("yellowblock", 2.6, 3.6, 0, 1.75, 1.75, 1.75, .5)
    k.bush(-3.2, .4)
    k.bush(.3, .4, r=.45, mat="lightleaf")
