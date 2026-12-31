"""A rain barrel at the left-hand corner."""


def draw(k):
    k.cyl("wood", -4.52, -.55, 0, .45, 1.35)
    for z in (.25, 1.0):
        k.cyl("metal", -4.52, -.55, z, .48, .14)
    k.cyl("water", -4.52, -.55, 1.35, .34, .03)
