"""Loose Cube Bay: the next lot of loose cubes, waiting on its own bit of quay to be packed."""


def draw(k):
    def planks():
        k.box("wood", 2.95, -1.55, 0, 3.9, 1.25, .12)
        for i in range(6, 10):
            x = -4.41 + .98 * i + (.02 if i == 6 else 0)
            k.box("cream" if i % 2 else "redblock", x, -2, 0, .94 if i == 6 else .98, .45, .16)
    k.on_ground(planks)
    for i, mat in enumerate(("greenblock", "redblock", "blueblock", "yellowblock", "greenblock")):
        k.box(mat, 1.6 + .66 * i, -1.45, .12, .54, .5, .66)
