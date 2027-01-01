"""A turret at each end: the tall one by the tall tower."""


def draw(k):
    for x, h, mat in ((-4.44, 3.3, "redblock"), (4.44, 2.3, "greenblock")):
        k.cyl("lightwood", x, .55, 0, .48, h)
        k.cyl("cream", x, .55, h, .54, .22)
        k.cone(mat, x, .55, h + .22, .55, .04, 1.25)
        k.window(x, .02, h - 1.3, .4, .7)
