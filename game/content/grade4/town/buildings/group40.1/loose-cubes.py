"""Loose Cubes: the ones waiting to be packed, on a pallet by the wall."""


def draw(k):
    k.box("lightwood", 1.9, -1.2, 0, 3.1, 1, .16)
    for x, mat in ((.85, "greenblock"), (2, "redblock"), (2.95, "blueblock")):
        k.box(mat, x, -1.1, .16, .75, .8, .75)
